"""student-feedback batch_feedback.py on fictional students only (FAKE-0001, FAKE-0002).

No network and no API key: a fake client stands in for the Anthropic SDK. Every
file the script writes goes to a temporary folder outside this checkout."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace as NS

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "batch_feedback", ROOT / "skills/student-feedback/scripts/batch_feedback.py")
bf = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(bf)

A1 = "Carbon moves from the air into living things"
A2 = "Matter cycles, energy does not"


def paper(pid, name, answers):
    return {"paper_id": pid, "course": "Biology", "lesson": "Fictional lesson: Cycles of Matter",
            "date": "2026-11-16", "display_name": name, "kicker": "BIOLOGY / REVISION",
            "aspects": [A1, A2], "answers": answers}


PAPERS = [
    paper("FAKE-0001", "Avery Q.", [
        {"code": "NOTES:99:CA1", "aspect": A1, "question": "Where does a tree's mass come from?",
         "answer": "Avery thinks the plant takes in carbon dioxide and turns it into sugar"},
        {"code": "NOTES:99:CA2", "aspect": A2, "question": "Does energy cycle?", "answer": ""}]),
    paper("FAKE-0002", "Jordan T.", [
        {"code": "NOTES:99:CA1", "aspect": A1, "question": "Where does a tree's mass come from?",
         "answer": "from the soil"},
        {"code": "NOTES:99:CA2", "aspect": A2, "question": "Does energy cycle?",
         "answer": "energy leaves as heat so it has to keep coming from the sun"}]),
]

GOOD_1 = {
    "aspects": [{"name": A1, "level": "Developing", "evidence": "takes in carbon dioxide and turns it into sugar"},
                {"name": A2, "level": "Evidence unavailable", "evidence": ""}],
    "how_you_did": "You trace carbon dioxide into the sugar a plant builds. The energy question was blank.",
    "question": "If the carbon in sugar came from the air, where does a tree's weight come from?",
    "revision_questions": [{"code": "NOTES:99:CA1",
                            "question": "You wrote \"turns it into sugar.\" What does the plant build from that sugar?"}],
    "possible_ai": "no", "ai_reason": "", "teacher_notes": "",
}
BAD_2 = {  # Haiku-style miss: evidence is not the student's words
    "aspects": [{"name": A1, "level": "Beginning", "evidence": "mass comes from soil nutrients"},
                {"name": A2, "level": "Proficient", "evidence": "energy leaves as heat"}],
    "how_you_did": "You see that energy leaves as heat. Where a tree's mass comes from is still developing.",
    "question": "If soil weighed the same before and after a tree grew, where did the mass come from?",
    "revision_questions": [{"code": "NOTES:99:CA1", "question": "Where could the mass come from besides soil?"},
                           {"code": "NOTES:99:CA2", "question": "Where does the heat go after it leaves?"}],
    "possible_ai": "no", "ai_reason": "", "teacher_notes": "",
}
GOOD_2 = dict(BAD_2, aspects=[{"name": A1, "level": "Beginning", "evidence": "from the soil"},
                              {"name": A2, "level": "Proficient", "evidence": "energy leaves as heat"}])


class FakeBatches:
    def __init__(self, replies):
        self.replies = replies  # model -> {paper_id: output dict}
        self.created = []
        self.id_map = None

    def create(self, requests):
        self.created.append(requests)
        return NS(id="msgbatch_fake_%d" % len(self.created))

    def retrieve(self, batch_id):
        return NS(processing_status="ended")

    def results(self, batch_id):
        reqs = self.created[int(batch_id.rsplit("_", 1)[1]) - 1]
        for r in reqs:
            model = r["params"]["model"]
            out = self.replies[model][self.id_map[r["custom_id"]]["paper_id"]]
            usage = {"input_tokens": 400, "cache_creation_input_tokens": 0,
                     "cache_read_input_tokens": 1200, "output_tokens": 600}
            stop = "end_turn"
            if isinstance(out, tuple):  # (output, stop_reason) for a reply that did not end normally
                out, stop = out
            # Sonnet 5.6 replies can start with a thinking block before the text (2026-12-22).
            msg = NS(content=[NS(type="thinking", thinking=""), NS(type="text", text=json.dumps(out))],
                     usage=usage, stop_reason=stop)
            yield NS(custom_id=r["custom_id"], result=NS(type="succeeded", message=msg))


def fake_client(replies, id_map):
    b = FakeBatches(replies)
    b.id_map = id_map
    return NS(messages=NS(batches=b))


class PayloadPrivacy(unittest.TestCase):
    def test_no_name_id_or_date_reaches_the_api(self):
        id_map = bf.custom_ids(PAPERS)
        body = json.dumps(bf.build_requests(id_map, "claude-sonnet-5-6"))
        for secret in ["Avery", "Jordan", "FAKE-0001", "FAKE-0002", "2026-11-16", "Q.", "T."]:
            self.assertNotIn(secret, body)
        self.assertIn("[name] thinks the plant", body)
        self.assertEqual(sorted(r["custom_id"] for r in json.loads(body)), ["p0001", "p0002"])

    def test_system_blocks_are_cached_and_same_lesson_papers_sit_together(self):
        reqs = bf.build_requests(bf.custom_ids(PAPERS), "claude-sonnet-5-6")
        for r in reqs:
            self.assertEqual([b["cache_control"]["type"] for b in r["params"]["system"]], ["ephemeral"] * 2)
            self.assertEqual(r["params"]["output_config"]["format"]["type"], "json_schema")
        self.assertEqual(reqs[0]["params"]["system"][1], reqs[1]["params"]["system"][1])

    def test_refuses_paths_inside_a_git_checkout(self):
        with self.assertRaises(bf.Refused):
            bf.private_path(ROOT / "tests" / "state.json", "State file")


class Checks(unittest.TestCase):
    def test_good_paper_passes(self):
        self.assertEqual(bf.check_paper(PAPERS[0], GOOD_1), [])

    def test_invented_quote_is_caught(self):
        self.assertIn("evidence is not the student's own words", bf.check_paper(PAPERS[1], BAD_2))

    def test_blank_rated_and_missing_revision_question_are_caught(self):
        out = json.loads(json.dumps(GOOD_1))
        out["aspects"][1] = {"name": A2, "level": "Beginning", "evidence": "x"}
        out["revision_questions"] = []
        problems = bf.check_paper(PAPERS[0], out)
        self.assertIn("blank aspect rated Beginning", problems)
        self.assertIn("revision questions do not match the answered slides", problems)

    def test_voice_rules(self):
        out = dict(GOOD_1, how_you_did="Great job — your AI answer is amazing, Avery.")
        problems = " ".join(bf.check_paper(PAPERS[0], out))
        for bit in ["dash", "'great job'", "'ai'", "'amazing'", "names the student"]:
            self.assertIn(bit, problems)


class SubmitCollect(unittest.TestCase):
    def test_failed_paper_goes_to_the_next_model_and_cost_is_counted(self):
        id_map = bf.custom_ids(PAPERS)
        replies = {"claude-haiku-5-5": {"FAKE-0001": GOOD_1, "FAKE-0002": BAD_2},
                   "claude-sonnet-5-6": {"FAKE-0002": GOOD_2}}
        api = fake_client(replies, id_map)
        models = ["claude-haiku-5-5", "claude-sonnet-5-6"]
        state = {"models": models, "batches": [bf.submit(api, id_map, models[0])]}
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            self.assertTrue(bf.collect(api, id_map, state, out, models))
            self.assertEqual(len(api.messages.batches.created), 2)
            self.assertEqual([r["custom_id"] for r in api.messages.batches.created[1]], ["p0002"])
            report = json.loads((out / "p0002.json").read_text())
            self.assertEqual(report["name"], "Jordan T.")
            self.assertEqual(report["layout"], "lesson_onepage")
            s = bf.summary(id_map, state)
        self.assertEqual(s["counts"], {"ready": 2})
        haiku = bf.cost_of("claude-haiku-5-5", {"input_tokens": 400, "cache_read_input_tokens": 1200,
                                                "output_tokens": 600})
        sonnet = bf.cost_of("claude-sonnet-5-6", {"input_tokens": 400, "cache_read_input_tokens": 1200,
                                                  "output_tokens": 600})
        self.assertAlmostEqual(s["cost_usd"], round(2 * haiku + sonnet, 4))
        row = bf.runs_cells(s, state)
        self.assertEqual(row["Route"], "API: claude-haiku-5-5 then claude-sonnet-5-6, half-price batch")
        self.assertEqual(row["Estimated cost"], "$%.4f" % s["cost_usd"])
        self.assertEqual(row["Batch ref"].count("batch"), 2)
        self.assertTrue(row["Occurrence id"].startswith("slides_feedback_api:"))
        self.assertEqual(bf.runs_cells(s, state, finished=False)["Estimated cost"], "unknown")

    def test_last_model_failure_is_held_for_katherine(self):
        id_map = bf.custom_ids(PAPERS)
        api = fake_client({"claude-sonnet-5-6": {"FAKE-0001": GOOD_1, "FAKE-0002": BAD_2}}, id_map)
        state = {"models": ["claude-sonnet-5-6"], "batches": [bf.submit(api, id_map, "claude-sonnet-5-6")]}
        with tempfile.TemporaryDirectory() as tmp:
            bf.collect(api, id_map, state, Path(tmp), ["claude-sonnet-5-6"])
            self.assertFalse((Path(tmp) / "p0002.json").exists())
        self.assertEqual(bf.summary(id_map, state)["counts"], {"ready": 1, "needs you": 1})


class StopReasons(unittest.TestCase):
    def test_a_reply_that_did_not_end_normally_is_held_even_if_it_parses(self):
        # Sonnet 5.6 can stop with schema_enforcement_failed or max_tokens (2026-12-22).
        id_map = bf.custom_ids(PAPERS)
        api = fake_client({"claude-sonnet-5-6": {"FAKE-0001": GOOD_1,
                                                 "FAKE-0002": (GOOD_2, "schema_enforcement_failed")}}, id_map)
        state = {"models": ["claude-sonnet-5-6"], "batches": [bf.submit(api, id_map, "claude-sonnet-5-6")]}
        with tempfile.TemporaryDirectory() as tmp:
            bf.collect(api, id_map, state, Path(tmp), ["claude-sonnet-5-6"])
            self.assertTrue((Path(tmp) / "p0001.json").exists())
            self.assertFalse((Path(tmp) / "p0002.json").exists())
        self.assertEqual(bf.summary(id_map, state)["counts"], {"ready": 1, "needs you": 1})


class NamesThatAreWords(unittest.TestCase):
    def test_will_as_a_word_is_kept_and_will_as_a_name_is_blanked(self):
        self.assertEqual(bf.blank_name("The cell will divide.", "Will"), "The cell will divide.")
        self.assertEqual(bf.blank_name("My partner and Will think so.", "Will"), "My partner and [name] think so.")
        self.assertEqual(bf.blank_name("Will thinks the cell will divide.", "Will"), "Will thinks the cell will divide.")
        self.assertEqual(bf.blank_name("Will thinks it splits.", "Will"), "[name] thinks it splits.")

    def test_feedback_using_the_word_passes(self):
        p = paper("FAKE-0003", "Will B.", [
            {"code": "NOTES:99:CA1", "aspect": A1, "question": "Where does a tree's mass come from?",
             "answer": "The cell will divide and the plant takes in carbon dioxide"},
            {"code": "NOTES:99:CA2", "aspect": A2, "question": "Does energy cycle?", "answer": ""}])
        out = json.loads(json.dumps(GOOD_1))
        out["aspects"][0]["evidence"] = "the plant takes in carbon dioxide"
        out["how_you_did"] = "You will see carbon dioxide go into the plant. The energy question was blank."
        out["revision_questions"] = [{"code": "NOTES:99:CA1", "question": "What will the plant build from it?"}]
        self.assertEqual(bf.check_paper(p, out), [])
        out["how_you_did"] = "Nice thinking, Will. The energy question was blank."
        self.assertIn("student text names the student", bf.check_paper(p, out))

    def test_ordinary_names_are_blanked_in_any_case(self):
        self.assertEqual(bf.blank_name("avery thinks the plant takes in co2", "Avery"),
                         "[name] thinks the plant takes in co2")
        self.assertEqual(bf.blank_name("my name is jordan and i think soil", "Jordan"),
                         "my name is [name] and i think soil")
        self.assertEqual(bf.blank_name("Me and avery think so. Avery said soil", "Avery"),
                         "Me and [name] think so. [name] said soil")
        out = dict(GOOD_1, how_you_did="nice work, avery. The energy question was blank.")
        self.assertIn("student text names the student", bf.check_paper(PAPERS[0], out))


class Interruption(unittest.TestCase):
    def test_retry_batch_is_saved_before_the_wait_and_never_sent_twice(self):
        id_map = bf.custom_ids(PAPERS)
        replies = {"claude-haiku-5-5": {"FAKE-0001": GOOD_1, "FAKE-0002": BAD_2},
                   "claude-sonnet-5-6": {"FAKE-0002": GOOD_2}}
        api = fake_client(replies, id_map)
        models = ["claude-haiku-5-5", "claude-sonnet-5-6"]
        state = {"models": models, "batches": [bf.submit(api, id_map, models[0])]}
        saved = []
        real_retrieve = api.messages.batches.retrieve

        def retrieve(batch_id):
            if batch_id.endswith("_2"):
                raise ConnectionError("network dropped during the wait")
            return real_retrieve(batch_id)
        api.messages.batches.retrieve = retrieve
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ConnectionError):
                bf.collect(api, id_map, state, Path(tmp), models,
                           save=lambda s: saved.append(json.loads(json.dumps(s))))
            last = saved[-1]
            self.assertEqual([b["batch_id"] for b in last["batches"]], ["msgbatch_fake_1", "msgbatch_fake_2"])
            self.assertTrue(last["batches"][0]["read"])
            api.messages.batches.retrieve = real_retrieve
            self.assertTrue(bf.collect(api, id_map, last, Path(tmp), models))
        self.assertEqual(len(api.messages.batches.created), 2)
        self.assertEqual(bf.summary(id_map, last)["counts"], {"ready": 2})

    def test_reply_with_a_field_per_slide_is_tidied_and_rendered(self):
        papers = PAPERS[1:]
        id_map = bf.custom_ids(papers)
        keyed = dict(GOOD_2, revision_questions={"q1_NOTES_99_CA1": "Where could the mass come from besides soil?",
                                                 "q2_NOTES_99_CA2": "Where does the heat go after it leaves?"})
        api = fake_client({"claude-sonnet-5-6": {"FAKE-0002": keyed}}, id_map)
        state = {"batches": [bf.submit(api, id_map, "claude-sonnet-5-6")]}
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(bf.collect(api, id_map, state, Path(d), ["claude-sonnet-5-6"]))
            out = json.loads((Path(d) / "p0001.json").read_text(encoding="utf-8"))
        self.assertEqual(state["results"]["p0001"][-1]["problems"], [])
        self.assertEqual([r["code"] for r in out["revision_questions"]], ["NOTES:99:CA1", "NOTES:99:CA2"])
        schema = api.messages.batches.created[0][0]["params"]["output_config"]["format"]["schema"]
        self.assertEqual(schema["properties"]["revision_questions"]["required"], ["q1_NOTES_99_CA1", "q2_NOTES_99_CA2"])

    def test_errored_request_reads_as_retry(self):
        self.assertEqual(bf.status_of({"problems": ["batch request errored"]}), "retry")


class Cost(unittest.TestCase):
    def test_batch_is_half_price(self):
        u = {"input_tokens": 1_000_000, "output_tokens": 1_000_000}
        self.assertAlmostEqual(bf.cost_of("claude-sonnet-5-6", u), 6.0)
        self.assertAlmostEqual(bf.cost_of("claude-sonnet-5-6", u, batch=False), 12.0)

    def test_estimate_runs_offline(self):
        usage, cost = bf.estimate(PAPERS, "claude-sonnet-5-6")
        self.assertGreater(usage["cache_read_input_tokens"], 0)
        self.assertLess(cost, 0.05)


if __name__ == "__main__":
    unittest.main()
