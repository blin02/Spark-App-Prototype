Imports and constants


from pyspark.sql.funct ions
from pyspark.sql.functions
import datetime


from apollo common.service.transform_service import TransformService


class TransformEnigmaBizRaw(TransformService):


def
init__(self):
super ()
init_
6


def transform_dataframe(self, df, delivery_date):


def


def


This function performs transformation for Enigma business data.
@param df: Dataframe object of the data source
oparam delivery_date: Date in string type, must be one of these date formats:
@return: Dataframe object of the transformed data


delivery_date_dt self._parse date_str(delivery_ date)
delivery_date
delivery_date_dt.strftime("$Y-%m-%d')


for col in df.columns:
df = df.withColumnRenamed(col, col.replace("_", ""))


df. createOrReplaceTempView("enigma_biz_raw")
df_enigma_biz_snowflake
self.spark.sql('""
SELECT
enigma_id,
company_ _name,
primary_street_address
primary_street address 2"
primary_city,
primary_state,
primary_zip,
infogroup_id,
address_ ,
address_
address_,
address 3,
address 4.
associated_person_0
assoc iated
Person_
1,


---


import
col, lit
inport to timestamp


YYYYMMDD or YYYY-MM-DD


class TransformEnigmaTxnRaw(TransformService):


associated person
associated_person_3,
associated_ person
phone_number_0.
phone number 1.
phone_number_2,
phone_number 3,
phonenumber 4.
corporate_structure,
registrations
state
registrations 0_issue_ date,
registrations 0_ file number,
year_incorporated,
CAST( industry


predicted_naics_code AS INT) AS industry_beta 0 predicted_naics_code,
beta_
CASTI
industry_beta
O
_predicted sic code AS
INT) AS industry_ beta_0_predicted
Sic code
CAST(industry_beta_1_predicted_naics _code AS INT) AS industry_beta_1_predicted_naics_code,
CASTindustry_beta 0 predicted_mcc code AS INT) AS industry_beta_0_predicted_mcc_code,
CAST( industry beta
_predicted sic code AS INT) AS industry_beta. 1_predicted_sic_code
CAST( industry. _beta
_predicted_mcc_code AS INT) AS industry_beta_1_predicted_mcc_code
CAST(industry_beta_2 predicted naics code AS INT) AS 1ndustry beta 2 predicted naics code,
CAST(industrv _beta_2 _predicted_sic_code AS INT) AS industry_beta_2_predicted_sic_code,
CAST(industry_beta_2_predicted_mcc code AS INT) AS industry_beta_2 predicted_mcc_code,
CASTindustry_beta_3 predicted _naics_code AS INT) AS industry_ beta 3. _predicted _naics code
CAST( industry_beta_3_predicted_sic
CAST( industry_beta_3_predicted
code
AS INT) AS industry_beta 3_predicted_sic_code
mcc code AS
CAST(industry beta 4 predicted naics code AS INT)
INT) As industry.
beta_ "3 predicted_mcc_code,
CAST industry beta 4 predicted S1C code
AS industry_beta 4 _predicted_naics_code,
AS INT) AS industry beta 4_predicted_sic_code,
CAST(industry_beta
CAST(business_bankruptcy_bankruptcy_flag AS Boolean) AS business_ bankruptcy bankruptcy_
predicted mcc_ code AS INT) AS industry_beta A. predicted_mcc_code,
business_bankruptcy_bankruptcy_records,
flag,
case_number,
business bankruptcy_ bankruptcy_ records 0 chapter type,
business, bankruptcy bankruptcy_ records_ 0 filing. date,
warn_act. notifications
layoff or_ closing,
warn act
notifications


notice_received_date,
CAST (warn_act_notificat ions.
employees impacted AS


CAST (warn act notifications 0_total employees AS INT) AS warn_act_notifications,
INT) AS
warn_act_notifications 0 employees_impacted
CAST(warn_act notificat: ions
percentage impacted AS FLOAT) AS warn
total employees,
warn_act_notifications
layoff_or_closing_date
act_notifications 0_percentage_impacted
warn_act_notifications_0_reason,
operating_status_status


CAST(operating_status_confidence_score AS INT) AS operating status_confidence_score,
operating_status_last_updated
FROM enigma. biz rak
E


df_enigma_biz_snowflake.withColumn("delivery_date",
to ti mestamp(lit(delivery_date
"yyyy-MM-dd HH:mm:ss'))
" 12:00:00"),


df_enigma_biz_snowflake


return df_enigma_biz_snowflake


transform_dataframe(self, df, delivery_date):
This function performs transformation for Enigma Transaction data.
@paran df: Dataframe object of the data source
@paran delivery_date: Date in string type, must
Greturn: Datafrane object of
be


one of these date formats:
the transformed data


YYYYMMDD r YYYY--MM-DD


delivery. date
delivery_date = delivery_date_dt.strftine('4y-4m-sd"
self._parse_date_str(delivery_date)


for col in df.columns:
df = df.withColumnkenamed(col.


col.replace("_","_"))


df.create0rReplaceTempView("enigma. Iin_raw
df_enigma_txn_snowflake = self -spark.sql("""
SFLECT
enigna_id,
end_date,
date_accessible,
CAST(card_transactions_stability


daily _coverage ratio` AS FLOAT) AS card_transactions_stability. raw_ 1m daily_coverage _ratio,
CAST(card transactions_stability raw_lm days present
CAST(`Card transactions stability
AS INT) AS
monthly_coverage_ratio' AS FLOAT)
transactions stability_raw
card
IUY
CAST(card tr ansacti ions, stability. ray 1n
raw 1a
days_present,
CAST(card_transact ions_stability raw 18_start date' AS STRING) AS card_transactions_stability
months _present AS INT) AS card_transactions_stability_raw_1m_months_present.
4AS card transact ions stabi ility raw_1m
monthly_coverage_ratio,
CAST(
Card. transact ions stabllity row 11 week
CAST(card_transactions_stability aw 1w weeks_present
coverage_ratio
ST
_Faw_ 1m
start_date,
AS FLOAT)
INT) AS card_transactions_stability
card.
transactions stability
CAST(card
transact ions_stability_ raw 3m_daily Cover rage
AS
raw 1m
weekly_coverage_ratio.
CAST( Card transi act lons, stability raw_3w days _present
atio"
transact ions stability raw 3m daily coverage_ratio,
raw 1n weeks_present,
AS FLOAT) AS card
CAST( card tra anisact lons, stability Faw 38
AS
INT) AS card_transactions_stability_raw_3m_gays_present,
CAST(*card ,transe
CAST(*Card transactions_stabi ility_raw 38_start_date AS STRING) AS cardatransactions stability_raw_3m. start_date,
ions_stability_raw 3m_months_present' AS INT) AS card,
monthly_coverage_ratio
AS
FLOAT) AS card_transactions_ stabitity_raw_3m_monthly_coverage_ratio,
CAST(card transactions stability_rav38, weekly coverageratio AS FLOAT) AS card transactions stability raw, 3in_ weekly cover rage_ ratio,
transactions_stability_ raw
months_present
CAST(
CAST(*Card transactions stabilit raw_12m_daily_coverage_ratio AS FLOAT) AS card_transactions stability raw, 12m daily cover rage rati0,
card tr anisact lons, st ab lity raw 31 MPeks present AS IND)
CAST(`card transactions stability_rav 12m days_present' AS INT)
AS Card_transactions_stability_raw
weeks_present,
CAST(card
transact
ions_stability
transactions stability.
card
CAST(
,raw


monthly _coverage ratio' AS FLOAT)
AS card tr ansac tions Stability raw 12m monthly_coverage_ratio,
12m_days_present,


card transact: ions ste abi lity faw
Fav 12m
CAST(*card_transactions_stability
12m_months_present AS INI) AS card_transactions stability raw 12m months_present,
raW128 start
CAST( card_transactions stability_raw121 weekly_coverage ratio
date' AS STRING) AS card_transactions_stability .raw_12m start date
CAST(card _transactions_stability raw 12"_week present
AS FLOAT) AS card_transactions stability _raw12m weekly_coverage_ratio,
CAST(`card. custome
faw 18 average_daily_count
AS
INT)
AS
card,
CAST(card customers raw 1s_start date
ransactions,
AS
AS


FLOAT)
stab. ility_ raw_12n_weeks_present,
AS STRING)
AS card_ customers rak 1In, average_daily count
CASTcard customers raw 3m_average_daily count' AS FLOAT) AS card, customers raw_3m _average_daily count.


card_customers raw l_start date,
CAST( card_customers raw_im_start_date
AS STRING)
CAST(card customers raw_12m_average_daily count AS FLOAT) AS card_customers _raw 12n
AS card cus tomers_ Fav 3n_ start date,
CAST( card_ customer rS _rak 12m start date
CAST(card_revenue raw
AS
STRING)
CAST( card revenue raw
1m_start_date AS STRING) _AS card_revenue_raw 1m_start_date
_raw 1m


CAST(`card _revenue_raw_3n average_monthly_amount AS AS FLOAT) AS card_revenue_raw_12m_aver rage_monthly _amount
1n_average_monthly_amount' AS FLOAT) AS card_revenue
AS card customers _rak ,12m start_ date.
average_daily_count,
average_nonthly_amount.
CAST(`card _revenue_raw_3m_start_date
AS FLOAT) AS
card_ revenue rak
CAST(card revenue raw 12n average_monthly amount
AS STRING)
card_revenue _ raw
3m_average_monthly_amount,
CAST(`card_revenue
start_ date.
raw 12m


start_date
CAST( card_revenue_growth_raw_3n rate AS FLOAT) AS card_revenue growth_raw_3m_rate,
STRING) AS card_revenue raw_12n_start_ date
AS


CASTcard revenue_growth_raw 3n_rate_sa
CAST(`card revenue growth_raw 3n start date
AS FLOAT) AS card_revenue_growth_raw_3m_rate_sa,
CAST( card revenue _growth raw_12m rate
AS
STRING)
12m_rate


AS card_revenue _growth_raw 3m start_date,
CAST( card revenue growth raw 12m start date
AS FLOAT) AS
card_revenue_growth
CAST
AS STRINGI
raw
card


_init_(self):
super()._init_()
