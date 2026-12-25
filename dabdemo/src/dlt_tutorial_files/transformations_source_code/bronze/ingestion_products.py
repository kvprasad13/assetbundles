from pyspark import pipelines as dp
from pyspark.sql.functions import col


# Please edit the sample below
product_rules={
    'rule_1':"product_id IS NOT NULL",
    "rule_2":" price >= 0"
}

@dp.table(name='products_stg')
@dp.expect_all_or_drop(product_rules)
def products_stg():
  return spark.readStream.table("dltvara.source.products")