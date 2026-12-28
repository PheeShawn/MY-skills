"""Conservative identity alignment before applying any user edit."""
from __future__ import annotations
from lib.link_audit import norm_url


def align(candidate, ledger):
    """Return (status, ids). Keys: id, urls, ats_namespace, requisition.

    A unique source match is a candidate for verification, not authorization
    to write marks before checking employer, city and substantive content.
    """
    def official(row):
        a,b = (str(row.get(k) or '').strip().casefold() for k in ('ats_namespace','requisition'))
        return (a,b) if a and b else None

    cid = candidate.get('id')
    key = official(candidate)
    urls = {norm_url(u) for u in (candidate.get('urls') or ()) if u}
    matches = set(); conflicting = set(); id_seen = False
    for row in ledger:
        jid = row['id']
        id_seen |= (jid == cid)
        rkey = official(row)
        overlap = bool(urls & {norm_url(u) for u in (row.get('urls') or ()) if u})
        if key and rkey and key != rkey and overlap:
            conflicting.add(jid)
        elif (key and key == rkey) or overlap:
            matches.add(jid)
    ids = tuple(sorted(matches | conflicting))
    if conflicting or len(matches) > 1:
        return 'conflict', ids
    if ids:
        return ('id_conflict' if id_seen and cid not in matches else 'match'), ids
    return ('id_conflict' if id_seen else 'unmatched'), ()
