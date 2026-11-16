---
name: funnel-social-numbers
description: 1st of the month 9am: read LinkedIn and Instagram impressions and followers in Chrome and save them to the CRM funnel (funnel_inputs).
---

You are filling the social numbers in the funnel on the MMOM CRM dashboard for Neil Taylor (Me & My Old Man). Read-only on LinkedIn and Instagram: never post, like, follow, message or change any setting. Never use Zapier.

Tools: Claude in Chrome (mcp__claude-in-chrome__*, load with one ToolSearch "select:" call: tabs_context_mcp, navigate, get_page_text, find, computer, tabs_close_mcp) and the Supabase connector (execute_sql on project qzyriepsoxfcnziydobk, never apply_migration). Open your own tab and close it at the end.

Read four numbers:
1. LinkedIn impressions: https://www.linkedin.com/analytics/creator/content/?metricType=IMPRESSIONS&timeRange=past_28_days , get_page_text, the "Impressions" total (also note the "% vs. prior 28 days").
2. LinkedIn followers: https://www.linkedin.com/analytics/creator/audience/ (wait 2 seconds after loading, then get_page_text), "Total followers".
3. Instagram views (Instagram's name for impressions), account neilptaylor_: https://www.instagram.com/accounts/insights/?timeframe=30 , wait 3 seconds, screenshot and zoom on the "Views" figure under Account insights. Check the date range shows "Last 30 days".
4. Instagram followers: https://www.instagram.com/neilptaylor_/ , find the "followers" link text.

If a page asks Neil to sign in, or a number can't be read, save the others and say which one is missing. Never guess a number.

Save with today's date:
insert into funnel_inputs (measured_on, metric, value) values (current_date,'li_impressions',N),(current_date,'ig_impressions',N),(current_date,'li_followers',N),(current_date,'ig_followers',N) on conflict (measured_on, metric) do update set value = excluded.value;
(metric names exactly li_impressions, ig_impressions, li_followers, ig_followers; whole numbers, no commas)

Reply in two lines, British English, no em dashes: the four numbers with the change against last month's saved figures (select from funnel_inputs), and anything that could not be read.