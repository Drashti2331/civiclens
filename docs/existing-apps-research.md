CivicLens: Existing Application Research

Researched on 26 December 2026 from web search results. The apps were not installed or tested. “Not found” means this search did not find it, not that it does not exist.

1. Swachhata-MoHUA
Purpose: official sanitation and civic grievance app of the Ministry of Housing and Urban Affairs, developed with Janaagraha.
Citizen side: register with mobile OTP, post a photo, location captured with it, add a landmark, track status, vote, give feedback, reopen a complaint.
Admin side: city officials assign complaints to field staff, who upload a proof photo on resolving.
Technologies: internal stack not found.
Strength: official, linked to city bodies.
Limitation: focused mainly on cleanliness.
Sources: https://sbmurban.org/swachhtha-app, https://apps.apple.com/ae/app/swachhata-mohua/id1124033628
2. FixMyStreet
Purpose: street problem reporting, started in the UK by mySociety in 2007.
Citizen side: report by location, see existing reports, subscribe to one. The report goes to the responsible authority by email or web service.
Admin side (Pro): case management, moderation, statistics, heatmap.
Duplicates: suggests reports within a configurable radius.
Technologies: open source; Perl, JavaScript, PostgreSQL with PostGIS.
Strength: mature and reusable.
Limitation: AI photo classification not found.
Sources: https://github.com/mysociety/fixmystreet, https://fixmystreet.org/pro-manual/print/
3. SeeClickFix 311 CRM (CivicPlus)
Purpose: commercial resident request system for local governments.
Citizen side: self-service requests and automated updates.
Admin side: central inbox, map-based routing, assignment, reporting.
AI and duplicates: suggests a category from the photo; detects and merges duplicates.
Technologies: internal stack not found; offers API integrations.
Strength: complete workflow, already uses AI.
Limitation: commercial; pricing on request.
Sources: https://www.civicplus.com/seeclickfix-311-crm/unified-platform/, https://www.civicplus.com/blog/crm/is-your-legacy-311-process-working-against-you/
4. IChangeMyCity (Janaagraha)
Purpose: civic complaints and community action, centred on Bengaluru agencies.
Citizen side: set location on a map, post a complaint, get email updates, follow up.
Admin side: separate apps for agency heads (dashboards) and elected representatives.
Technologies: internal stack not found.
Strength: community and accountability features.
Limitation: some app store reviews report slowness and access problems.
Sources: https://play.google.com/store/apps/details?id=com.ichangemycityjanaagraha.core, https://www.janaagraha.org/i-change-my-city/
5. Ushahidi
Purpose: open source information collection and interactive mapping.
Citizen side: submissions through surveys and other channels such as SMS and email.
Admin side: categories, filters, map and data views, CSV export.
Location and tracking: reports are geolocated; posts can be triaged with workflows.
Technologies: REST API backend in PHP, separate browser client.
Strength: very flexible.
Limitation (our assessment): general purpose, so civic routing needs configuration.
Source: https://github.com/ushahidi/platform
6. Open311
Purpose: an open API standard (GeoReport v2), not an app, so it has no citizen or admin screens of its own.
Submission and tracking: list service types, create a request with a location, check its status by ID.
Strength: lets different systems work together.
Limitation: photo upload is not part of the core specification.
Source: https://raw.githubusercontent.com/open311/open311.github.io/d65f0b9a6fb527bcb1836b1f986c5375c39541e1/GeoReport/v2/index.md
Comparison
App	Photo reports	AI category	Duplicate help	Open source
Swachhata	Yes	Not found	Voting	Not found
FixMyStreet	Yes	Not found	Radius suggestions (Pro)	Yes
SeeClickFix	Yes	Yes	Detect and merge	No (commercial)
IChangeMyCity	Yes	Not found	Not found	Not found
Ushahidi	Configurable	Not found	Not found	Yes
Open311	Extensions	Not part of standard	Not part of standard	Open standard
CivicLens (planned)	Yes	Yes	Location + text + image	Planned
What CivicLens can do differently

AI photo categories and duplicate detection already exist, so they are not unique on their own. These are our proposed differences; none was found in the sources above.

Explainable severity: show a priority score with its reasons.
Three-signal duplicate check: combine distance, text and image similarity, then let the citizen support the existing complaint.
Resolution check: compare before and after photos and flag doubtful closures for a human to review.
Confidence-based review: when the model is unsure, ask the citizen or an administrator instead of guessing.
Privacy blur: hide faces and number plates before publishing (stretch goal).