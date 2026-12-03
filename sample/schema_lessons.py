"""Prepare and check the ordinary lessons used in the schema examples."""
import json
import unittest

from tests.support import WorkshopCase


class SchemaLesson(WorkshopCase):
    def test_examples(self):
        self.publish(session="schema-source", title="同式取一支", premises="A & A", conclusion="A")
        self.enter(session="schema-source")
        source_step = self.step(self.root, "A", "and-elim")
        self.choose(self.choices(source_step), self.premise)
        self.check().one("section", **{"data-check": "ready"})
        receipt = self.submit()
        review = self.review(receipt)
        frozen = review.one("article", **{"data-frozen-step": source_step})
        self.assertEqual(frozen["data-frozen-formula"], "A")
        self.assertEqual(int(frozen["data-frozen-origin"]), self.premise)
        review.one("span", **{"data-origin": self.premise, "data-origin-formula": "A & A"})
        number = review.one("section", **{"data-review": None})["data-review"]

        self.publish(session="schema-chain", title="先取复合支",
                     premises="((A & B) & (A & B)) & Z", conclusion="A & B")
        self.enter(session="schema-chain")
        preceding_formula = "(A & B) & (A & B)"
        prior = self.step(self.root, preceding_formula, "and-elim")
        self.choose(self.choices(prior), self.premise)
        self.check().one("li", **{"data-checked-step": prior, "data-step-result": "passed"})
        print("POINTWISE_SCHEMA_SOURCE " + json.dumps({
            "submission": number,
            "source_step": source_step,
            "premise": "A & A",
            "conclusion": "A",
            "preceding_step": prior,
            "preceding_formula": preceding_formula,
        }, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    unittest.main()
