from unittest import TestCase
from sync import validate, project
from recipes import cost


class PublicCatalogTest(TestCase):
    def setUp(self):
        self.rows = [dict(model_name=f'm{i}', supported_endpoint_types=['openai'], quota_type=0,
                          official_input_price_usd=2, official_output_price_usd=10) for i in range(10)]
        self.previous=project(self.rows)

    def test_partial_or_invalid_feed_cannot_replace_snapshot(self):
        for rows in [[],self.rows[:8],self.rows+[self.rows[0]],
                     [dict(r,official_output_price_usd=None) for r in self.rows]]:
            with self.assertRaises(ValueError):
                validate(dict(success=True,data=rows),self.previous)
        for field,value in [('official_input_price_usd',-1),('quota_type',True),('model_name','=cmd'),('supported_endpoint_types', ['<html>'])]:
            with self.assertRaises(ValueError):
                project([{**self.rows[0],field:value}])

    def test_safe_fields_only_and_missing_rate_is_not_free(self):
        rows = [dict(r,internal_note='private') for r in self.rows]
        self.assertEqual(project(rows[::-1]),self.previous)
        rows[0]['official_input_price_usd']=0
        rows[1]['official_output_price_usd']=12
        rows[-1]['model_name']='new-model'
        current=validate(dict(success=True,data=rows),self.previous)
        self.assertIsNone(cost(current['m0']))
        self.assertEqual(cost(current['m1']),(2,12,100))
        self.assertEqual(current.keys()-self.previous.keys(),{'new-model'})
        self.assertEqual(self.previous.keys()-current.keys(),{'m9'})
