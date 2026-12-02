from typing import Dict, List
import logging

from flask_app.database.models import session, ItemFe


log = logging.getLogger(__name__)


def add_items(items: List[Dict]) -> int | None:
    items_list = []
    for item in items:
        stmt = session.query(ItemFe).filter(ItemFe.item == item["item"]).one_or_none()
        if stmt is None:
            items_list.append(item)

    session.bulk_insert_mappings(ItemFe, items_list)
    session.commit()
    log.info(f"В таблицу добавлено: {len(items_list)} строк")
    return len(items_list)


def get_items(subsys) -> List:
    stmt = (
        session.query(ItemFe.item, ItemFe.bundle_qty, ItemFe.orig_supp)
        .filter(ItemFe.subsys == subsys)
        .all()
    )
    return stmt


def get_supp(subsys):
    stmt = session.query(ItemFe.orig_supp).filter(ItemFe.subsys == subsys).all()
    log.info(f"get_supp return: {stmt}")
    if stmt:
        return stmt[0][0][2:7:]
