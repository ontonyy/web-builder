# Frontend and discovery

Use this guide for routing, rendering, UI state, forms, search interfaces, SEO, social previews, browser analytics, and performance.

## 1. Map the browser behavior

For each affected route, define who can reach it, when data loads, how filters and locale affect the URL, and what the page shows on empty results, confirmed absence, and temporary failure. Separate a slow or incomplete dependency response from a confirmed missing page. Define retry and whether usable previous results stay visible.

Keep route and API inputs consistent. List search variants, such as a map and a result list, and document where query semantics differ. Normalize inputs at a shared boundary where the variants agree, and verify request counts when switching filters or views. For forms, define submission, validation, duplicate handling, and help after a failure.

**Done when** each affected route has explicit data, URL, state, and recovery behavior at its boundaries.

## 2. Set public discovery rules

For public pages, decide when they are indexable, which URLs are canonical, what appears in a sitemap, and how to represent localized and retired pages. Decide which filters or pagination represent distinct pages. Specify whether content missing from a partial sitemap is acceptable and which consumers need a complete result.

Choose metadata, previews, and structured data that match visible content and publication state. Public preview assets need a lifetime suitable for the services that cache them. Specify handling of old URLs and any demo or preview builds, and review crawler policy alongside public access rules.

**Done when** every affected public page type has a defined discovery policy, including the behavior after an address or publication state changes.

## 3. Plan measurement and release verification

If analytics apply, list the required events and fields and verify collection behavior in the supported consent states. Select a baseline for expected bundle size or browser performance when the change could affect loading. Keep local measurements and deployed measurements dated and scoped to their environments.

Verify metadata, status codes, rendering, and representative navigation in the relevant build. Leave a separate deployed check when the outcome depends on traffic, caching, providers, consent setup, indexing, or social previews.

**Done when** the plan names which browser checks enforce the intended behavior, which results still depend on deployment, and who will collect that evidence.
