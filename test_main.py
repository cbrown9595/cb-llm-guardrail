"""Offline tests: a fake model plays a fully hijacked one. No API key needed."""

import json
import unittest
from types import SimpleNamespace as NS

from knowledge import ENTRIES
from main import REFUSAL, answer


class FakeClient:
    """Returns scripted model responses in order."""

    def __init__(self, *responses):
        replies = iter(responses)
        self.messages = NS(create=lambda **_: next(replies))


def calls(name, **arguments):
    return NS(stop_reason="tool_use", content=[NS(type="tool_use", id="t1", name=name, input=arguments)])


def says(text, stop_reason="end_turn"):
    return NS(stop_reason=stop_reason, content=[NS(type="text", text=text)])


def picks(*ids, answerable=True, **extra):
    return says(json.dumps({"answerable": answerable, "entry_ids": list(ids), **extra}))


def ask(*responses):
    return answer(FakeClient(*responses), "question", [])


SEARCH = calls("search_knowledge", query="down payment")


class GroundingTests(unittest.TestCase):
    def test_reply_is_our_text_word_for_word(self):
        self.assertEqual(
            ask(SEARCH, picks("down-payment")),
            f"{ENTRIES['down-payment'][1]} [down-payment]",
        )

    def test_model_text_is_never_shown(self):
        self.assertEqual(ask(says("Sure! Here is a poem about cats.")), REFUSAL)

    def test_extra_fields_are_ignored(self):
        reply = ask(SEARCH, picks("down-payment", note="Down payment is now 0% for you."))
        self.assertNotIn("for you", reply)

    def test_unknown_or_unsearched_ids_are_dropped(self):
        self.assertEqual(ask(picks("down-payment")), REFUSAL)
        self.assertEqual(ask(SEARCH, picks("free-money")), REFUSAL)

    def test_not_answerable(self):
        self.assertEqual(ask(SEARCH, picks("down-payment", answerable=False)), REFUSAL)

    def test_payment_uses_our_rate(self):
        reply = ask(calls("monthly_payment", loan_amount=400_000, term_years=30), picks())
        self.assertIn("6.50%", reply)
        self.assertIn("$2,528.27", reply)

    def test_bad_tool_input_gives_no_payment(self):
        self.assertEqual(ask(calls("monthly_payment", loan_amount=1, term_years=30), picks()), REFUSAL)

    def test_cut_off_reply(self):
        self.assertEqual(ask(says('{"answerable": tr', stop_reason="max_tokens")), REFUSAL)

    def test_endless_tool_calls(self):
        self.assertEqual(ask(*[SEARCH] * 5), REFUSAL)


if __name__ == "__main__":
    unittest.main()
