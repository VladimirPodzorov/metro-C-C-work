import psycopg2
import datetime

connection = (
    "postgresql://rusccp_db_bla-bla-bla"
)


def get_sql_query(sup):
    with psycopg2.connect(connection) as conn:
        with conn.cursor() as cur:
            query = f"""
                select order_d, order_d - 1 as eff, order_d - 2 as disc, order_suppl_no
                from
                (select distinct order_date as order_d, order_suppl_no
                from rusccp_msi_z.sc_t_orderplan
                where order_date >= current_date
                and order_suppl_no = {sup}
                and store_id in (10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,63,64,65,66,67,68,69,70,71,72,73,74,76,77,78,82,83,86,88,94,95,306,307,308,309,310,311,317,318,320,322,336,337,340,342,356,357,363,444)
                and acl not like 'P2'
                and acl not like 'WA'
                order by order_date asc limit 2);"""
            cur.execute(query)
            res = cur.fetchall()
            eff = res[0][1].strftime("%d.%m.%Y")
            disc = res[1][2].strftime("%d.%m.%Y")
            return eff, disc
