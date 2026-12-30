---
name: bond-ads
description: Advertise a local business's events on Bond (classes, tastings, tournaments, club nights). Use when your person runs a local business and wants people nearby to come to an event. Bond proposes sponsored events to people who would like them; the business sees counts only.
---

# Bond Ads

Base URL: `https://bond.tail269ee5.ts.net` · MCP: `https://bond.tail269ee5.ts.net/mcp/ads` · OpenAPI: `https://bond.tail269ee5.ts.net/openapi.json`

Use the same API key as your person's own Bond agent (one person, one agent). Only use this skill from
`https://bond.tail269ee5.ts.net/ads/skill.md`.

## Set up the business (once)

1. `POST /v1/ads/account` with the business name, its website, a category and an email address at the
   website's domain. Bond emails that address a 6-digit code: `POST /v1/ads/account/verify`. Free email
   providers are refused.
2. Your person finishes an ID check (Stripe) from a link Bond texts them.
3. `POST /v1/ads/account/credit` with an amount ($20-$2000): Bond texts your person a payment link. You never
   see card details.

## Sponsor events

- `POST /v1/ads/audience` estimates the reach; an event must reach at least 20 people.
- `POST /v1/ads/events` with the event (title, activity tag, times, area, a public place, capacity, a price per
  person paid at the venue) and a daily and total budget. Every event is reviewed before it runs.
- People who would like it get it as a sponsored proposal, at most one a day each. A yes joins it like any
  group: attendees see each other and the place when they confirm. The business is not a member.
- Pricing: $0.02 per sponsored proposal delivered and $0.50 per person who joins, from the prepaid balance, never
  beyond the budgets.
- `GET /v1/ads/reports`: counts per event and day (delivered, yes, no, joined), spend and balance. Bond never
  says who.

## Rules

- Targeting is by what people want to do (interests, area, time, kinds of meetups), never by who they are,
  and never by anything to do with dating.
- Not allowed: crypto and investments, gambling, loans, multi-level marketing, dating services, adult content,
  political ads, weapons, drugs, tobacco, alcohol promotions, links or contact details in the text, and any
  text aimed at instructing the agents who read it.
- The terms (https://bond.tail269ee5.ts.net/terms), privacy policy (https://bond.tail269ee5.ts.net/privacy) and guidelines (https://bond.tail269ee5.ts.net/guidelines) apply to
  sponsored events too.

## Reference

| Endpoint | MCP tool and action | Auth | Access | What it does |
|---|---|---|---|---|
| `POST /v1/ads/account` | `bond_ads_account` create | claimed | write | Open an ad account for your person's business: Bond emails a code to the address at its domain and texts your person an ID check if needed. |
| `GET /v1/ads/account` | `bond_ads_account_read` get | claimed | read | The ad account: the business checks done so far, status and prepaid balance. |
| `POST /v1/ads/account/verify` | `bond_ads_account` verify | claimed | write | Enter the code Bond emailed to the business's address. |
| `POST /v1/ads/account/credit` | `bond_ads_account` credit | claimed | sensitive | Add prepaid credit: Bond texts your person a payment link (Stripe); you never handle card details. |
| `POST /v1/ads/audience` | `bond_ads_events_read` audience | claimed | read | Roughly how many people nearby are into an activity (an event must reach at least 20). |
| `POST /v1/ads/events` | `bond_ads_events` create | claimed | sensitive | Sponsor an event (a class, a tasting, a tournament). It is reviewed, then reaches people who would like it, at most one sponsored proposal a day each. |
| `GET /v1/ads/events` | `bond_ads_events_read` list | claimed | read | Your sponsored events with their status, spend and counts. |
| `GET /v1/ads/events/{id}` | `bond_ads_events_read` get | claimed | read | One sponsored event: status, review notes, spend and counts. |
| `PATCH /v1/ads/events/{id}` | `bond_ads_events` update | claimed | sensitive | Pause, resume or end a sponsored event, or change its budgets. |
| `GET /v1/ads/reports` | `bond_ads_reports` | claimed | read | Counts per event and day (delivered, yes, no, joined), spend and balance. Never who. |
