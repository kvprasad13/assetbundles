from pyspark import pipelines as dp
from pyspark.sql.functions import col


# Please edit the sample below
customer_rules={
    'rule_1':"customer_id IS NOT NULL",
    "rule_2":"customer_name IS NOT NULL"
}

@dp.table(name='customers_stg')
@dp.expect_all_or_drop(customer_rules)
def customers_stg():
  return spark.readStream.table("dltvara.source.customers")