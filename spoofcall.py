"""Manage your own SIP account. Requires requests and a scoped portal API key."""
import argparse
import os
import sys
import requests


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sip-account-id", type=int)
    parser.add_argument("--callerid", help="Numeric caller ID for an authorized test")
    parser.add_argument("--plan-id", type=int)
    args = parser.parse_args()
    key = os.environ.get("SPOOFWAVE_API_KEY")
    if not key:
        parser.error("Set SPOOFWAVE_API_KEY to a portal key with call:read (and call:write for updates).")
    payload = {}
    if args.callerid:
        if not args.callerid.isascii() or not args.callerid.isdigit() or not args.sip_account_id:
            parser.error("--callerid must be numeric and requires --sip-account-id.")
        payload.update(callerid=args.callerid, sip_account_id=args.sip_account_id)
    if args.plan_id is not None:
        if args.plan_id < 1:
            parser.error("--plan-id must be positive.")
        payload["plan_id"] = args.plan_id
    try:
        response = requests.post("https://spoofwave.com/api/call",
                                 headers={"Authorization": f"Bearer {key}"},
                                 json=payload, timeout=30)
        data = response.json()
        if not response.ok or data.get("success") is False:
            print(f"Request rejected (HTTP {response.status_code}). Check the key, scopes and account.", file=sys.stderr)
            return 1
        print(data)
        return 0
    except (requests.RequestException, ValueError):
        print("Request failed or returned invalid JSON. No automatic retry was made.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
