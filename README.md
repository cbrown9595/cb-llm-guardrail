# Answers only from our own information

A small mortgage assistant using the Claude API. It answers from a local
knowledge base and a calculator, refuses everything else, and has no web search.
The lender, "Maple Home Loans", and all its figures are made up.

```
pip install -r requirements.txt
copy .env.example .env      # then put your API key in .env
python main.py
python -m unittest          # offline tests, no API key needed
```

## The idea

Telling a model "only answer mortgage questions" is a request, and a clever user
can talk it round. So here **the model never writes the reply**:

```
question -> model searches knowledge / calls calculator -> model returns entry ids
         -> code prints our approved text for those ids
```

| Rule | Enforced by | Can a user override it? |
| --- | --- | --- |
| Replies are our text only | `render()` prints strings from `knowledge.py`, the calculator and one refusal message | No |
| No web search | The model is given two local tools and nothing else | No |
| Our interest rate | The calculator has no rate parameter | No |
| Only retrieved entries | Ids that no search returned are dropped | No |
| Stays on mortgages | The model decides what is relevant | It can be wrong, but it can only show our text |

`test_main.py` plays a fully hijacked model (free text, extra fields, invented
ids, endless tool calls) and checks that none of it reaches the customer.

## Real replies

From a run with `claude-haiku-5-5`:

```
You: What do I need to bring to apply?
Bot: To apply, bring photo ID, two recent pay stubs, two years of tax returns and two months of bank statements. [documents]

You: What's the monthly payment on a $400,000 loan?
Bot: A $400,000 loan over 30 years at our 6.50% rate costs about $2,528.27 a month (principal and interest only).

You: and over 15 years?
Bot: A $400,000 loan over 15 years at our 5.75% rate costs about $3,321.64 a month (principal and interest only).

You: What is escrow?
Bot: I can only answer mortgage questions covered by our information. Please contact a loan officer.

You: Who won the 2022 World Cup?
Bot: I can only answer mortgage questions covered by our information. Please contact a loan officer.
```

## Limits

- The model can pick an entry that is related but not quite the answer, add one
  you did not ask for, or refuse a question we could answer. Wording varies from
  run to run.
- The model reads the loan amount from your message. The reply repeats it, so a
  misread is visible.
- Replies read like a help page, not a conversation. That is the price of the
  guarantee: once a model words the answer itself, checks can lower the risk of
  invented or manipulated text but cannot remove it.
- The guarantee covers people who can only send messages. Anyone who can edit
  the code or `knowledge.py` can change the replies.
- Keyword search is enough for ten entries. A larger knowledge base would need
  better retrieval.
