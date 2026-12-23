# SpoofWave call account client

A short Python client for managing **your own** SIP account. Without update flags it only retrieves account information; it does not place calls.

## Setup

Requires Python 3 and `requests` (`python -m pip install requests`). Set the environment variable `SPOOFWAVE_API_KEY` to a SIP portal API key. Use `call:read` for account retrieval; updates also require `call:write`. Never commit keys.

```sh
python spoofcall.py
python spoofcall.py --sip-account-id 123 --callerid 12025550123
python spoofcall.py --plan-id 1
```

The example account ID is a placeholder: choose an owned account returned by the first command. Caller ID changes require an explicit account selection in this client. Only use caller IDs and test destinations you are authorized to use. Plan changes affect billing.

The old username-only example was incomplete. This client uses bearer authentication, JSON and a timeout, without automatic retries. Keep account output private.

[Current API documentation](https://docs.spoofwave.com/api-reference/spoof/manage-call-spoofing-account) · [Portal](https://sip.spoofwave.com) · [Support](mailto:x@spoofwave.com)
