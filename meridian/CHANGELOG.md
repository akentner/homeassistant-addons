## [1.101.0](https://github.com/rynfar/meridian/compare/meridian-v1.100.0...meridian-v1.101.0) (2026-12-24)

### Features

- make the Antigravity request body limit configurable ([#1696](https://github.com/rynfar/meridian/issues/1696))
  ([fa2a147](https://github.com/rynfar/meridian/commit/fa2a14703267e5538057940194124eabfcb43df5))

### Bug Fixes

- **build:** read Git provenance without rewriting the index ([#1676](https://github.com/rynfar/meridian/issues/1676))
  ([c2e52ad](https://github.com/rynfar/meridian/commit/c2e52adf477163d17c30c9e0e9815fd3fe8499d9))
- **claude-code:** keep notes and advisor progress captions out of subagent sessions
  ([#1702](https://github.com/rynfar/meridian/issues/1702))
  ([f541631](https://github.com/rynfar/meridian/commit/f541631901fe51a8be32f87c96e829d1430535a2))
- detect pi's own User-Agent so 0.87+ traffic reaches the pi adapter
  ([#1699](https://github.com/rynfar/meridian/issues/1699))
  ([ff0bf35](https://github.com/rynfar/meridian/commit/ff0bf354d69f3121524873ff3a188ae5986a388c))
- **proxy:** lift stale quota benches on fresh post-mark usage readings
  ([#1706](https://github.com/rynfar/meridian/issues/1706))
  ([84b8970](https://github.com/rynfar/meridian/commit/84b897050d99f8f029b9aef5bc3bcc43fe6ee141))
- **session:** recover fenced session turns and fail fast with 409
  ([#1705](https://github.com/rynfar/meridian/issues/1705))
  ([2fc427c](https://github.com/rynfar/meridian/commit/2fc427c0aa6cc76b294bf4bf6778b4b88aa3c4ca))

## [1.100.0](https://github.com/rynfar/meridian/compare/meridian-v1.99.0...meridian-v1.100.0) (2026-12-22)

### Features

- advertise Claude Opus and Sonnet 5.6 and validate adaptive thinking
  ([#1697](https://github.com/rynfar/meridian/issues/1697))
  ([5d51f20](https://github.com/rynfar/meridian/commit/5d51f2044f7b2fb2502f01809567ad32852ad480))

### Bug Fixes

- **pi:** honor parent conversation's [1m] rate-limit pause on side calls
  ([#1691](https://github.com/rynfar/meridian/issues/1691))
  ([fc5f567](https://github.com/rynfar/meridian/commit/fc5f56743c24f0543f688c061c397352dfa0a531))
- **proxy:** classify CLI-rejected unparseable tool JSON under maxTurns=1
  ([#1693](https://github.com/rynfar/meridian/issues/1693))
  ([250fa7c](https://github.com/rynfar/meridian/commit/250fa7c3851ce59ea1b20f07572943403f6c85b5))

## [1.99.0](https://github.com/rynfar/meridian/compare/meridian-v1.98.0...meridian-v1.99.0) (2026-12-21)

### Features

- **antigravity:** validate agy 1.5.17 and use its 1M Gemini window
  ([#1611](https://github.com/rynfar/meridian/issues/1611))
  ([f5ccb72](https://github.com/rynfar/meridian/commit/f5ccb72449f908a8d1abe1bbc98353b1ffe3abb6))
- **auth:** cookie login for the admin pages when MERIDIAN_API_KEY is set
  ([#1594](https://github.com/rynfar/meridian/issues/1594))
  ([67a3eb3](https://github.com/rynfar/meridian/commit/67a3eb3e88e7238a598ff37a767ef4e4d74eaab3))
- **passthrough:** bound client tool results by a fraction of the context window
  ([#1596](https://github.com/rynfar/meridian/issues/1596))
  ([dad8ae3](https://github.com/rynfar/meridian/commit/dad8ae356e1398ce17d46df4211e797a37dcfaee))
- **proxy:** tell the person when Claude Code compacted the context
  ([#1597](https://github.com/rynfar/meridian/issues/1597))
  ([41fa90e](https://github.com/rynfar/meridian/commit/41fa90efbbdbb1339635e5d353dc0aade84e7973))

### Bug Fixes

- **antigravity:** accept replayed Claude Code requests and resolve bare-family effort
  ([#1665](https://github.com/rynfar/meridian/issues/1665))
  ([e4dd2d2](https://github.com/rynfar/meridian/commit/e4dd2d2f1562f7290c0e9da55702841706e0ed3e))
- **antigravity:** hold the newest tool-result round instead of double-charging it
  ([#1662](https://github.com/rynfar/meridian/issues/1662))
  ([c83cee6](https://github.com/rynfar/meridian/commit/c83cee6e8358a1dbbc1daa22cfeec0148db48d17))
- **antigravity:** reduce 2-byte UTF-8 token overestimate and honor MERIDIAN_AGY_CHUNKED_HISTORY=0
  ([#1689](https://github.com/rynfar/meridian/issues/1689))
  ([0905c79](https://github.com/rynfar/meridian/commit/0905c7933d59a54828bf19e4f423dc89981f55bc))
- **chatgpt:** distinguish cancelled dispatch from connection failure
  ([#1674](https://github.com/rynfar/meridian/issues/1674))
  ([9523b68](https://github.com/rynfar/meridian/commit/9523b68b4c43e58536d61aa4be786388778d64fa))
- **deps:** update bundled brace-expansion, fast-uri, and hono ([#1688](https://github.com/rynfar/meridian/issues/1688))
  ([affa66e](https://github.com/rynfar/meridian/commit/affa66ec8a5a5932691799f21aa512591d90b36c))
- **instance-import:** merge chatgpt.seatRenewalHours by seat id
  ([#1687](https://github.com/rynfar/meridian/issues/1687))
  ([221b310](https://github.com/rynfar/meridian/commit/221b31071eb209c87fddcd0d35345793c498ba01))
- **openai:** translate Chat Completions tool_choice ([#1666](https://github.com/rynfar/meridian/issues/1666))
  ([#1690](https://github.com/rynfar/meridian/issues/1690))
  ([27c9df3](https://github.com/rynfar/meridian/commit/27c9df36a51a90153b53f317b9318b671b97f1ca))
- pass grep tool pattern with -e so a leading dash is not an option
  ([#1667](https://github.com/rynfar/meridian/issues/1667))
  ([5140d2a](https://github.com/rynfar/meridian/commit/5140d2aff7885e6bc2edd122e885563a5c68c460))
- **pi:** write a cold side-call fork at the default cache tier
  ([#1634](https://github.com/rynfar/meridian/issues/1634))
  ([6f9e2db](https://github.com/rynfar/meridian/commit/6f9e2db7e2a089c6550de43690d3a8d264556b6f))
- **plugin:** load the OpenCode 2 plugin on released hosts ([#1540](https://github.com/rynfar/meridian/issues/1540))
  ([cdb329f](https://github.com/rynfar/meridian/commit/cdb329fc33b3b552e88dffc054f449ca421f9977))
- preserve refused tool-call batches in JSON passthrough ([#1538](https://github.com/rynfar/meridian/issues/1538))
  ([010d5d1](https://github.com/rynfar/meridian/commit/010d5d149aa13b981fc29902b1b46762058a0d24))
- **proxy:** register tools added mid-conversation ([#1664](https://github.com/rynfar/meridian/issues/1664))
  ([038dd82](https://github.com/rynfar/meridian/commit/038dd820d78b0f8e96bfd70963803ca1b8ff2c8f))
- **proxy:** respect oauth usage retry delays ([#1587](https://github.com/rynfar/meridian/issues/1587))
  ([dc8bfce](https://github.com/rynfar/meridian/commit/dc8bfced585824366e250f64f1d1f492fa6bb626))
- **storage:** use rollback journals for telemetry and Antigravity state
  ([#1677](https://github.com/rynfar/meridian/issues/1677))
  ([900ad6d](https://github.com/rynfar/meridian/commit/900ad6d90094ad57eaa9d11fa083930d8c06531d))

### Performance

- **bookkeeping:** skip clean pinned pages in reconcile and batch SDK child deletions
  ([#1682](https://github.com/rynfar/meridian/issues/1682))
  ([fd85cea](https://github.com/rynfar/meridian/commit/fd85ceac54e7d4608040b5248c2bc8695e024ba1))

## [1.98.0](https://github.com/rynfar/meridian/compare/meridian-v1.97.0...meridian-v1.98.0) (2026-12-08)

### Features

- add a Homebrew formula for Meridian ([#1651](https://github.com/rynfar/meridian/issues/1651))
  ([a30e4ac](https://github.com/rynfar/meridian/commit/a30e4ac588b0e0ad3adfeab14ea113c05ce70828))

### Bug Fixes

- **antigravity:** accept tool-result batches larger than one input step
  ([#1656](https://github.com/rynfar/meridian/issues/1656))
  ([9b7754a](https://github.com/rynfar/meridian/commit/9b7754a9f8ce72187c76ec04f1466838c7f8a227))
- **antigravity:** report the latest model call as response usage
  ([#1653](https://github.com/rynfar/meridian/issues/1653))
  ([c5914fa](https://github.com/rynfar/meridian/commit/c5914fad4884a02c96944e9690d0c48884aaba1e))
- **antigravity:** return a real HTTP status when a stream fails before agy produces anything
  ([#1654](https://github.com/rynfar/meridian/issues/1654))
  ([d4efba1](https://github.com/rynfar/meridian/commit/d4efba19d90a3c4e645a79217691011bf75c706a))
- **antigravity:** split an oversized newest turn across input steps
  ([#1649](https://github.com/rynfar/meridian/issues/1649))
  ([dae35c3](https://github.com/rynfar/meridian/commit/dae35c3bdf062aec80911aea9ba212521a6f5270))

## [1.97.0](https://github.com/rynfar/meridian/compare/meridian-v1.96.0...meridian-v1.97.0) (2026-12-03)

### Features

- **adapters:** add Zed adapter ([#1595](https://github.com/rynfar/meridian/issues/1595))
  ([ad9d68a](https://github.com/rynfar/meridian/commit/ad9d68ac3a38d0d0ae8621f7ffd20db0e7695aa2))

### Bug Fixes

- **chatgpt:** normalize Responses stream labels ([#1629](https://github.com/rynfar/meridian/issues/1629))
  ([abd7a57](https://github.com/rynfar/meridian/commit/abd7a573010d6d90338bc3c28dee1d765d83d724))
- do not report failed auth checks as logout ([#1631](https://github.com/rynfar/meridian/issues/1631))
  ([f223d1f](https://github.com/rynfar/meridian/commit/f223d1f0e8896631e0c4814401225669ab166561))
- isolate unkeyed packed chat from resumable session mappings ([#1590](https://github.com/rynfar/meridian/issues/1590))
  ([52d1d22](https://github.com/rynfar/meridian/commit/52d1d22dbc2d78ca9a7a490b440769056709c15c))
- map Antigravity effort to discovered models ([#1563](https://github.com/rynfar/meridian/issues/1563))
  ([463c584](https://github.com/rynfar/meridian/commit/463c584e22e0014873aa8b325eb9fe83aa098b4c))
- **openai:** return a client error for malformed chat bodies ([#1640](https://github.com/rynfar/meridian/issues/1640))
  ([ae94907](https://github.com/rynfar/meridian/commit/ae94907c4cbbf4898444eb7200e0093d724f7cce))
- **pi:** warn when the server plugin is inactive ([#1643](https://github.com/rynfar/meridian/issues/1643))
  ([eb791b2](https://github.com/rynfar/meridian/commit/eb791b24869a3e25f55e8ef7d7997840bf4e1d2f))
- **responses:** reject invalid request shapes before dispatch ([#1639](https://github.com/rynfar/meridian/issues/1639))
  ([6a97fc5](https://github.com/rynfar/meridian/commit/6a97fc54f09ac546c7eed4e00791a3a5ff13cc57))
- return a client error for malformed responses json ([#1638](https://github.com/rynfar/meridian/issues/1638))
  ([17d2525](https://github.com/rynfar/meridian/commit/17d252578173723a611dcad695e49f4094731cc7))
- **session:** resume rewinds after a retained tool result ([#1646](https://github.com/rynfar/meridian/issues/1646))
  ([faa9df1](https://github.com/rynfar/meridian/commit/faa9df1dacb1ddfef8ef371e4134896521c2dedb))
- **session:** resume rewinds with split user turns ([#1645](https://github.com/rynfar/meridian/issues/1645))
  ([ae6400f](https://github.com/rynfar/meridian/commit/ae6400fd2208fdfc6b842e8ef596fbf127ae5a8f))
- **ui:** distinguish selected profiles from automatic routing ([#1641](https://github.com/rynfar/meridian/issues/1641))
  ([849d17f](https://github.com/rynfar/meridian/commit/849d17fc11c520c79906394dbe16f592020ddf47))

## [1.96.0](https://github.com/rynfar/meridian/compare/meridian-v1.95.1...meridian-v1.96.0) (2026-11-30)

### Features

- **antigravity:** size the context safety budget by model family
  ([#1600](https://github.com/rynfar/meridian/issues/1600))
  ([7e52145](https://github.com/rynfar/meridian/commit/7e521454f5027c3c1669f35fe4c00cfdff82e45c))

### Bug Fixes

- **antigravity:** deliver tool results above agy's 10 KB inline MCP limit through an allow-listed file
  ([#1625](https://github.com/rynfar/meridian/issues/1625))
  ([62dcea3](https://github.com/rynfar/meridian/commit/62dcea348b6bacde1250d59d67c7f500e92a4519))
- **antigravity:** ignore boundary whitespace in assistant text when matching history
  ([#1615](https://github.com/rynfar/meridian/issues/1615))
  ([868b837](https://github.com/rynfar/meridian/commit/868b837215e035b8a169370aba6cb53ec6fe92d4))
- **antigravity:** preserve context on resumed conversations ([#1628](https://github.com/rynfar/meridian/issues/1628))
  ([38e7051](https://github.com/rynfar/meridian/commit/38e70510fc5b002460171f177024a9a0aa53f203))
- **passthrough:** resume LiteLLM tool rounds with trailing reminders
  ([#1627](https://github.com/rynfar/meridian/issues/1627))
  ([8cf4078](https://github.com/rynfar/meridian/commit/8cf407825c0b091c649a336735c0e8a3dd089b5f))

## [1.95.0](https://github.com/rynfar/meridian/compare/meridian-v1.94.0...meridian-v1.95.0) (2026-11-30)

### Features

- bound Antigravity warm context and cold replay ([#1567](https://github.com/rynfar/meridian/issues/1567))
  ([54c352b](https://github.com/rynfar/meridian/commit/54c352b76a518305bf629146207fa2b66842a38b))
- keep Claude accounts on Extra Usage behind those with plan allowance
  ([#1550](https://github.com/rynfar/meridian/issues/1550))
  ([2f3d27f](https://github.com/rynfar/meridian/commit/2f3d27f2b597d3e13ec55e3f2c1dbbf4c8eb55bc))
- let a request choose five-minute prompt-cache entries ([#1579](https://github.com/rynfar/meridian/issues/1579))
  ([cd37bba](https://github.com/rynfar/meridian/commit/cd37bba91f28ecbdf8f4765ec57a93ddd97c8932))

### Bug Fixes

- **antigravity:** pause model deadlines while waiting for client tools
  ([#1560](https://github.com/rynfar/meridian/issues/1560))
  ([23d5c9b](https://github.com/rynfar/meridian/commit/23d5c9bcee70b083cf7fd6088f19494ac57f8677))
- **antigravity:** recover complete history after failed tool continuations
  ([#1561](https://github.com/rynfar/meridian/issues/1561))
  ([d065fb0](https://github.com/rynfar/meridian/commit/d065fb02cddddfe37d1d8582b449e4a83cd45f51))
- normalize Anthropic requests for Antigravity ([#1562](https://github.com/rynfar/meridian/issues/1562))
  ([8235f8c](https://github.com/rynfar/meridian/commit/8235f8cc8db8b3e1ece13870e0a7ce5b591af480))
- **session:** keep a proxy's transcript bookkeeping in the store it was created for
  ([#1599](https://github.com/rynfar/meridian/issues/1599))
  ([b051e2d](https://github.com/rynfar/meridian/commit/b051e2dcdb50d28c9cf7998c0c5e61241f9faafa))

## [1.94.0](https://github.com/rynfar/meridian/compare/meridian-v1.93.0...meridian-v1.94.0) (2026-11-22)

### Features

- **antigravity:** move the compatibility gate to agy 1.5.5 ([#1537](https://github.com/rynfar/meridian/issues/1537))
  ([ae78e27](https://github.com/rynfar/meridian/commit/ae78e27aaee649a4080376e20f96c134e3389fb7))
- **chatgpt:** a per-seat renewal interval, and each seat's renewal history
  ([#1546](https://github.com/rynfar/meridian/issues/1546))
  ([203cf57](https://github.com/rynfar/meridian/commit/203cf57c2c9bcd2d5fd58617bab484c249bea69f))
- **keepalive:** client-requested cache beats ([#1518](https://github.com/rynfar/meridian/issues/1518))
  ([f4d8288](https://github.com/rynfar/meridian/commit/f4d828813d733da2610e6e343df7825a0f95fc6d))
- **profiles:** keep login history and logout records per Claude credential
  ([#1545](https://github.com/rynfar/meridian/issues/1545))
  ([6c90e4f](https://github.com/rynfar/meridian/commit/6c90e4f7cf4b8b28b0f44866263600a62910a4b5))
- **profiles:** show each Claude account's free resets, and redeem one from /profiles
  ([#1576](https://github.com/rynfar/meridian/issues/1576))
  ([f411d9c](https://github.com/rynfar/meridian/commit/f411d9c4edc9c5646d9ce8d9285b946d9b817742))
- **transcripts:** clean idle profiles with an idle sweep that keeps process custody
  ([#1551](https://github.com/rynfar/meridian/issues/1551))
  ([e176fb3](https://github.com/rynfar/meridian/commit/e176fb35f1579775f6590d217b66563234827dfe))
- **ui:** show a refusal's note as the out-of badge's tooltip ([#1569](https://github.com/rynfar/meridian/issues/1569))
  ([ed2231b](https://github.com/rynfar/meridian/commit/ed2231b608de91faf444f684647af4dc0689f4d6))

### Bug Fixes

- **chatgpt:** match a vanished plugin checkout inside another package
  ([#1556](https://github.com/rynfar/meridian/issues/1556))
  ([4dad0cc](https://github.com/rynfar/meridian/commit/4dad0cc1c0dc9024b0eee40058719cec445ac94f))
- **chatgpt:** renew a seat whose access token chatgpt.com refused
  ([#1523](https://github.com/rynfar/meridian/issues/1523))
  ([ee0dfdb](https://github.com/rynfar/meridian/commit/ee0dfdb5b5fa23995610586b78b00e48f8273c34))
- **claude-code:** resume tool rounds after a one-request system reminder
  ([#1396](https://github.com/rynfar/meridian/issues/1396))
  ([e8b4199](https://github.com/rynfar/meridian/commit/e8b41995a22f987ec85b78a956395afa23640f7c))
- **errors:** preserve model usage refusals for client fallback
  ([#1586](https://github.com/rynfar/meridian/issues/1586))
  ([a60cc5a](https://github.com/rynfar/meridian/commit/a60cc5a08ccbee46ae76803a23ee2dbc571c85b6))
- make Antigravity client tool allowance configurable ([#1564](https://github.com/rynfar/meridian/issues/1564))
  ([bd30120](https://github.com/rynfar/meridian/commit/bd30120d903f982fe21bf1900ed61157731fa176))
- never auto-compact client-owned history in passthrough ([#1568](https://github.com/rynfar/meridian/issues/1568))
  ([44c72ad](https://github.com/rynfar/meridian/commit/44c72ad9bb1e0b4d3a9703741ba1ab4d3cfde716))
- **pi:** answer Oh My Pi side calls from an unpublished fork ([#1553](https://github.com/rynfar/meridian/issues/1553))
  ([a9ee337](https://github.com/rynfar/meridian/commit/a9ee337250601320ed72febca1b7e51ab82b63c1))
- **providers:** keep ChatGPT accounts out of the Claude card ([#1583](https://github.com/rynfar/meridian/issues/1583))
  ([0c9883e](https://github.com/rynfar/meridian/commit/0c9883eaf72e3ecaafd0ad49f35cd87a2b3cc63d))
- **routing:** keep a conversation on its account across a restart
  ([#1588](https://github.com/rynfar/meridian/issues/1588))
  ([2025381](https://github.com/rynfar/meridian/commit/2025381a2bc5df9d2bf166d5764de2a475ad30b1))
- **session:** let session cleanup keep up with the transcripts turns leave
  ([#1399](https://github.com/rynfar/meridian/issues/1399))
  ([22210a9](https://github.com/rynfar/meridian/commit/22210a9a25f3eeebead803b86211df15715f24ce))
- **session:** reclaim a torn turn lock left from before the current boot
  ([#1555](https://github.com/rynfar/meridian/issues/1555))
  ([307646b](https://github.com/rynfar/meridian/commit/307646b0ac81dce1bfcb1f63a332b2b565ff0b79))

## [1.93.0](https://github.com/rynfar/meridian/compare/meridian-v1.92.0...meridian-v1.93.0) (2026-11-17)

### Features

- make the OAuth usage cache TTL configurable ([#1502](https://github.com/rynfar/meridian/issues/1502))
  ([41bae4c](https://github.com/rynfar/meridian/commit/41bae4cbbc04d26c13b16c1df190311ae9e32c54))
- **profiles:** remove a Claude profile from the Profiles page ([#1493](https://github.com/rynfar/meridian/issues/1493))
  ([b70a7b0](https://github.com/rynfar/meridian/commit/b70a7b056fab08d0eb7cd40e578edfb975f0120b))
- **ui:** mark card activation with a brand strip and show the allowance badge
  ([#1544](https://github.com/rynfar/meridian/issues/1544))
  ([bf7835a](https://github.com/rynfar/meridian/commit/bf7835a0cfcff5679c61dfa0ee8a4ab585ae05be))

### Bug Fixes

- **chatgpt:** drop temperature and top_p, which the Codex backend refuses
  ([#1530](https://github.com/rynfar/meridian/issues/1530))
  ([b5ccb78](https://github.com/rynfar/meridian/commit/b5ccb788876b4b55f76d63ce6801f9e6286e09a7))
- classify the per-tier refusal that links usage credits and bench only its model
  ([#1542](https://github.com/rynfar/meridian/issues/1542))
  ([5226fbd](https://github.com/rynfar/meridian/commit/5226fbde773a90070c13e4886af4adb0b4e9163e))
- log recovered passthrough streaming turns as completed ([#1534](https://github.com/rynfar/meridian/issues/1534))
  ([d1d84bd](https://github.com/rynfar/meridian/commit/d1d84bd43e1f1af25b55916bb79e4c69fddca6b1))
- make signal-stopped Claude Code requests retryable ([#1533](https://github.com/rynfar/meridian/issues/1533))
  ([26f8bf9](https://github.com/rynfar/meridian/commit/26f8bf9358f5f223fcca5c791972ed18a8bae138))
- **profiles:** notice a plan that changed, not only one that is missing
  ([#1498](https://github.com/rynfar/meridian/issues/1498))
  ([9b8d9d1](https://github.com/rynfar/meridian/commit/9b8d9d150c743498bc735bf0b6e82c2dedca97b7))
- **profiles:** refuse a request pinned to a profile that does not exist
  ([#1529](https://github.com/rynfar/meridian/issues/1529))
  ([dc3e968](https://github.com/rynfar/meridian/commit/dc3e968872ebce6063707408118dcf7ffb327635))
- **session:** stop failing fresh keyed turns over a neighbor's slot writes
  ([#1532](https://github.com/rynfar/meridian/issues/1532))
  ([8451081](https://github.com/rynfar/meridian/commit/84510815ce753972d85ebd193223ce87b77cbf69))
- show Claude Extra Usage in dollars, not cents, and show spend past the limit
  ([#1549](https://github.com/rynfar/meridian/issues/1549))
  ([c58cfcf](https://github.com/rynfar/meridian/commit/c58cfcf26685893280cdc4cbf0824501a5847a41))
- **shutdown:** let a restart exit cleanly and its successor start at once
  ([#1539](https://github.com/rynfar/meridian/issues/1539))
  ([860beb7](https://github.com/rynfar/meridian/commit/860beb78a0393a4e4b5d08a3e8fc010c3efcd318))

### Performance

- **session:** stop fsyncing lock candidates and process gates ([#1548](https://github.com/rynfar/meridian/issues/1548))
  ([999465c](https://github.com/rynfar/meridian/commit/999465c28902a2498581aac3fdc611e5e2199744))

## [1.92.0](https://github.com/rynfar/meridian/compare/meridian-v1.91.0...meridian-v1.92.0) (2026-11-16)

### Features

- take usage figures from the followed instance, not from Anthropic
  ([#1499](https://github.com/rynfar/meridian/issues/1499))
  ([29dbb33](https://github.com/rynfar/meridian/commit/29dbb339334fdbfa58d604aefa07fdeaf821dacd))

## [1.91.0](https://github.com/rynfar/meridian/compare/meridian-v1.90.0...meridian-v1.91.0) (2026-11-14)

### Features

- **routing:** cool down profiles signed in to the refused account
  ([#1494](https://github.com/rynfar/meridian/issues/1494))
  ([48b00a3](https://github.com/rynfar/meridian/commit/48b00a3b59dbc26a581d8567027c018ffa6ac253))

### Bug Fixes

- **claude-code:** key in-process teammates by their name@team agent id
  ([#1520](https://github.com/rynfar/meridian/issues/1520))
  ([bd4128a](https://github.com/rynfar/meridian/commit/bd4128a3d22d0f04d267398430d9de876b0df41f))
- **passthrough:** keep a prefixed ToolSearch call inside the SDK
  ([#1526](https://github.com/rynfar/meridian/issues/1526))
  ([8c22ad8](https://github.com/rynfar/meridian/commit/8c22ad84b32fc3aeb8a80e48ba4274e047f9cd2f))
- reclaim turn locks whose own release failed ([#1525](https://github.com/rynfar/meridian/issues/1525))
  ([3a48b0d](https://github.com/rynfar/meridian/commit/3a48b0dddcc020704bb4d836683cadc83d918ef5))
- resume a history whose user messages were regrouped ([#1510](https://github.com/rynfar/meridian/issues/1510))
  ([84c2a83](https://github.com/rynfar/meridian/commit/84c2a83a938addcc5355d64d0d1af5f60fa0b03b))
- **routing:** bench a per-model weekly refusal only for that model
  ([#1524](https://github.com/rynfar/meridian/issues/1524))
  ([dacea62](https://github.com/rynfar/meridian/commit/dacea62623334e35898ecb6b907832aefff465de))

## [1.90.0](https://github.com/rynfar/meridian/compare/meridian-v1.89.0...meridian-v1.90.0) (2026-11-13)

### Features

- **models:** add Claude Fable 5.2 ([#1527](https://github.com/rynfar/meridian/issues/1527))
  ([eab8d9b](https://github.com/rynfar/meridian/commit/eab8d9bd8fe37154d4dbb47c9c0c8ed445d60f91))
- **profiles:** filter accounts by login state ([#1495](https://github.com/rynfar/meridian/issues/1495))
  ([663311e](https://github.com/rynfar/meridian/commit/663311e1c7da8e599ffdef330c8b2dfa4bdaf758))

### Bug Fixes

- **landing:** finishing a text selection on a card does not switch accounts
  ([#1496](https://github.com/rynfar/meridian/issues/1496))
  ([63c33fa](https://github.com/rynfar/meridian/commit/63c33faf0637bde3bf45ee188d069c0dabcc126a))

## [1.89.0](https://github.com/rynfar/meridian/compare/meridian-v1.88.0...meridian-v1.89.0) (2026-11-09)

### Features

- keep a stopped turn's session when the client discarded its output
  ([#1480](https://github.com/rynfar/meridian/issues/1480))
  ([3a700e3](https://github.com/rynfar/meridian/commit/3a700e365fef08b4549642746a9ccbf59c64d95e))

### Bug Fixes

- **auth:** refresh on Anthropic's "OAuth access token has expired" wording
  ([#1490](https://github.com/rynfar/meridian/issues/1490))
  ([b9e547e](https://github.com/rynfar/meridian/commit/b9e547e34fa9bd2f2ab0e0371091738a4438defe))
- avoid occupied store-lock writes and isolate native test fixtures
  ([#1506](https://github.com/rynfar/meridian/issues/1506))
  ([2297d61](https://github.com/rynfar/meridian/commit/2297d61e4f157ad6448dc787c64849f565f4377f))
- keep explicit models on refusal fallback ([#1505](https://github.com/rynfar/meridian/issues/1505))
  ([16c2149](https://github.com/rynfar/meridian/commit/16c214941bf3f05aa4015a70d8b81bd94857a88f))
- **landing:** size the (i) details popup to its card ([#1497](https://github.com/rynfar/meridian/issues/1497))
  ([e623e82](https://github.com/rynfar/meridian/commit/e623e82e53a810fe1638360c2526a349746ee9e5))
- probe liveness in the Docker healthcheck ([#1514](https://github.com/rynfar/meridian/issues/1514))
  ([89fab76](https://github.com/rynfar/meridian/commit/89fab76f546d29b151f90a8fa9dd7810c1adde52))
- **profiles:** a renamed profile keeps its place in the pool order
  ([#1489](https://github.com/rynfar/meridian/issues/1489))
  ([0e42051](https://github.com/rynfar/meridian/commit/0e4205137997fa87364deec5f9517ff6ab151e7c))
- **profiles:** keep password managers out of the page's text fields
  ([#1492](https://github.com/rynfar/meridian/issues/1492))
  ([74d1365](https://github.com/rynfar/meridian/commit/74d13657eee837da90af1a63261727c399f4247b))
- report safeguard refusals as refusals, not truncations ([#1513](https://github.com/rynfar/meridian/issues/1513))
  ([d482b89](https://github.com/rynfar/meridian/commit/d482b8951c2646d12a47700391919403275273fb))
- **session:** invalidate evicted JSON cache after durable commit
  ([67d02f5](https://github.com/rynfar/meridian/commit/67d02f56ba69b7e738aea67119ba5b1376ef0db0))
- **ui:** let long addresses and executable paths wrap on a phone
  ([#1491](https://github.com/rynfar/meridian/issues/1491))
  ([f6b3e8a](https://github.com/rynfar/meridian/commit/f6b3e8a2170e7f05fc9a0c14b032638c00cd0131))

## [1.88.0](https://github.com/rynfar/meridian/compare/meridian-v1.87.0...meridian-v1.88.0) (2026-11-02)

### Features

- **desktop:** redesign Meridian Desktop around the service clients use
  ([#1470](https://github.com/rynfar/meridian/issues/1470))
  ([d48599d](https://github.com/rynfar/meridian/commit/d48599db6bbd5d412bb39dd0ef38602fce36ad0a))
- hold back a weekly reserve on priority-routed profiles ([#1484](https://github.com/rynfar/meridian/issues/1484))
  ([2a806fd](https://github.com/rynfar/meridian/commit/2a806fde11656ac0be8d1274f858aca2e8bdd5a9))

### Bug Fixes

- **desktop:** address the post-merge review of the redesign ([#1473](https://github.com/rynfar/meridian/issues/1473))
  ([5de4cf3](https://github.com/rynfar/meridian/commit/5de4cf3ecdef7afbd1aaa1410018b09996a91f87))
- honor Pi's cache-only model refresh phase ([#1476](https://github.com/rynfar/meridian/issues/1476))
  ([6663c0f](https://github.com/rynfar/meridian/commit/6663c0f99c0bee7108ef348e205d1df2ca6aa4c0))
- map Chat Completions file parts to Claude documents ([#1482](https://github.com/rynfar/meridian/issues/1482))
  ([f331ffe](https://github.com/rynfar/meridian/commit/f331ffe71764167111879f6dcd91974925535759))
- **nix:** build packages with the consumer's nixpkgs ([#1475](https://github.com/rynfar/meridian/issues/1475))
  ([7a971fd](https://github.com/rynfar/meridian/commit/7a971fd11a75bcd65b596fe71bd92141aa04a74b))
- **passthrough:** keep Claude Code's own tool search working when it defers tools
  ([#1478](https://github.com/rynfar/meridian/issues/1478))
  ([3903db4](https://github.com/rynfar/meridian/commit/3903db448892c91cd4428ca3819ef9a00e449460))
- **profiles:** skip the default auth context when no profile uses it
  ([#1471](https://github.com/rynfar/meridian/issues/1471))
  ([6056b54](https://github.com/rynfar/meridian/commit/6056b54a7c6af97cb199381bbc1be578cee8136d))
- stop polling usage from hidden / and /profiles tabs ([#1477](https://github.com/rynfar/meridian/issues/1477))
  ([8404328](https://github.com/rynfar/meridian/commit/84043282aec4c83e29bc052943140abdeca8754a))
- support OpenCode Desktop 2.2 ([#1467](https://github.com/rynfar/meridian/issues/1467))
  ([034ec11](https://github.com/rynfar/meridian/commit/034ec1112df222b07ad1235a768ea662f17820cc))

## [1.87.0](https://github.com/rynfar/meridian/compare/meridian-v1.86.0...meridian-v1.87.0) (2026-10-27)

### Features

- check loaded plugins for updates alongside Meridian ([#1445](https://github.com/rynfar/meridian/issues/1445))
  ([a70a992](https://github.com/rynfar/meridian/commit/a70a992557ca72974af4b879a7ea2e556d091bce))
- list and redeem Claude banked resets ([#1429](https://github.com/rynfar/meridian/issues/1429))
  ([19b0f76](https://github.com/rynfar/meridian/commit/19b0f76230f97be833ffca83fa98fd75b2ff9be0))
- optional prompt-cache keepalive for idle sessions ([#1193](https://github.com/rynfar/meridian/issues/1193))
  ([1b643b1](https://github.com/rynfar/meridian/commit/1b643b1a59efa4a9f49616437d66ce683d8bf95a))
- **profiles:** flag profiles signed in to one account, show a card updating after sign-in, refresh pages in place
  ([#1446](https://github.com/rynfar/meridian/issues/1446))
  ([72da174](https://github.com/rynfar/meridian/commit/72da1744b93e94e48c2bde1ad64af179ca3175a5))

### Bug Fixes

- **antigravity:** expand a leading ~ in PI_CODING_AGENT_DIR for Pi setup
  ([#1456](https://github.com/rynfar/meridian/issues/1456))
  ([df3839e](https://github.com/rynfar/meridian/commit/df3839e3e7312606967c0a726b75b8a7618cb74b))
- **chatgpt:** list a seat as it was while its renewal is out ([#1463](https://github.com/rynfar/meridian/issues/1463))
  ([2534575](https://github.com/rynfar/meridian/commit/253457540f08b57ddbb376d6885949cada1d0184))
- delete old Claude Code transcripts again ([#1261](https://github.com/rynfar/meridian/issues/1261))
  ([3548ff2](https://github.com/rynfar/meridian/commit/3548ff28b3256e57691eb65cc2380f1d0b3f49ef))
- **opencode:** keep V2 compaction on the conversation's model tier
  ([#1458](https://github.com/rynfar/meridian/issues/1458))
  ([c433b20](https://github.com/rynfar/meridian/commit/c433b205de7d7f722368082c2c5b1633e8f684c4))
- **passthrough:** share built tool definitions between sessions
  ([#1410](https://github.com/rynfar/meridian/issues/1410))
  ([9d971d5](https://github.com/rynfar/meridian/commit/9d971d504d9f05ada8d9ff7a71670a3b447772ea))
- **settings:** put each control on its label's line and name the env var that overrides a setting
  ([#1443](https://github.com/rynfar/meridian/issues/1443))
  ([662fd4c](https://github.com/rynfar/meridian/commit/662fd4c15f52448882a3b52d546baa7e7007b2cd))

### Performance

- **passthrough:** share per-session tool lists between sessions
  ([#1444](https://github.com/rynfar/meridian/issues/1444))
  ([cb37785](https://github.com/rynfar/meridian/commit/cb3778580e0d578fe0e9f76e8e04df9bdab800f3))

### Upgrade notes

- **Transcript retention is opt-in and off by default (#1261).** Nothing is deleted unless you set
  `MERIDIAN_TRANSCRIPT_RETENTION_DAYS` or **Settings → Transcripts**. When it's on, Claude Code's own cleanup deletes
  _all_ of its files older than the period in each profile directory: transcripts (including conversations Meridian
  still maps, which then replay from client history), file history, plans, tasks, uploads, shell snapshots, debug logs
  and backups. The first cleanup after you turn it on can wait up to a day. See
  [transcript retention](https://github.com/rynfar/meridian/blob/main/docs/configuration.md).
- **Prompt-cache keepalive is opt-in and off by default (#1193).** Set `MERIDIAN_CACHE_KEEPALIVE=1` (or
  `cacheKeepalive: true`) to keep an idle subscription session's one-hour prompt cache warm with at most three small
  requests about 55 minutes apart. It only applies to main conversations on `claude-max` profiles and never to API-key
  or Extra Usage traffic. In a live A/B the next turn after a 65-minute pause was about 89% cheaper.
- **"Check for updates" now also covers loaded plugins (#1445).** With the check on, the npm package names of loaded
  plugins are sent to the registry, using the same toggle as Meridian's own check. If you route Meridian's check to a
  mirror with `MERIDIAN_UPDATE_CHECK_URL`, plugins are only checked once you also set `MERIDIAN_UPDATE_CHECK_REGISTRY`.
- **Banked resets (#1429)** appear in `GET /v1/usage/quota/all`, and `POST /v1/usage/quota/reset` redeems one only when
  you explicitly name the profile, grant and request ID. Inferred token profiles now report `not_oauth` on quota routes.
- **No macOS desktop download for this release.** The `desktop / mac` job failed at Apple notarization (HTTP 401), the
  same rejected credential as 1.85.0 and 1.86.0. npm, Docker (`ghcr.io/rynfar/meridian:1.87.0` and `:1.87`, linux/amd64
  and linux/arm64) and Nix are unaffected.

## [1.86.0](https://github.com/rynfar/meridian/compare/meridian-v1.85.0...meridian-v1.86.0) (2026-10-26)

### Features

- add the Meridian Pi extension and meridian setup --client pi ([#1408](https://github.com/rynfar/meridian/issues/1408))
  ([bd02173](https://github.com/rynfar/meridian/commit/bd021733deb054bbb95cacc0383fa816469e5773))
- read x-session-id as conversation identity on /v1/chat/completions
  ([#1426](https://github.com/rynfar/meridian/issues/1426))
  ([a5a939b](https://github.com/rynfar/meridian/commit/a5a939be8e3bd43e73b8750963900568530e6445))

### Bug Fixes

- **antigravity:** compact older assistant text in active tool loops
  ([#1437](https://github.com/rynfar/meridian/issues/1437))
  ([075e9e4](https://github.com/rynfar/meridian/commit/075e9e4736d3457e12dda1a0108531b9b5843e96))
- **chatgpt:** release a turn that fails before reaching the backend
  ([#1440](https://github.com/rynfar/meridian/issues/1440))
  ([c84af24](https://github.com/rynfar/meridian/commit/c84af243708578c0f15c92acad90fa68e364aaa9))
- **pi:** tier in-process pi-subagents children whose prompt is appended
  ([#1453](https://github.com/rynfar/meridian/issues/1453))
  ([5359f63](https://github.com/rynfar/meridian/commit/5359f63404645e6f44b335c5ba4f0dc755f5f7c5))
- require the Pi scrub in the live Pi harness and tell Pi users they need it
  ([#1452](https://github.com/rynfar/meridian/issues/1452))
  ([cb767de](https://github.com/rynfar/meridian/commit/cb767defa07c27e1459f7616cfa36129584a5db4))

### Upgrade notes

- **`x-session-id` on `/v1/chat/completions` is now conversation identity
  ([#1426](https://github.com/rynfar/meridian/issues/1426)).** A client that already sends `x-session-id` (for example
  for OpenRouter) now resumes one SDK session per value instead of replaying its full history each turn. Turns under one
  value are serialized and must append to the same history; a turn that lost the race gets HTTP 400
  `This session advanced while the request was waiting`. Send a distinct value per conversation, or omit the header.
  `x-opencode-session` and `x-session-affinity` still take precedence. See
  [docs/agents.md](https://github.com/rynfar/meridian/blob/meridian-v1.86.0/docs/agents.md).
- **Pi extension.** Run `meridian setup --client pi`, then pick a model under the `meridian` provider. Older
  `models.json` setups keep working and log one warning suggesting the extension. On a Claude subscription, Claude can
  refuse Pi's system prompt as third-party traffic unless Meridian also loads the
  [`@rynfar/meridian-plugin-pi-scrub`](https://github.com/rynfar/meridian/blob/meridian-v1.86.0/docs/plugins.md#official-plugins)
  server plugin.
- **Desktop.** No signed and notarized desktop download is attached to this release: the release workflow's Apple
  notarization credential was rejected (HTTP 401).

## [1.85.0](https://github.com/rynfar/meridian/compare/meridian-v1.84.0...meridian-v1.85.0) (2026-10-21)

### Features

- **session:** add opt-in SQLite bookkeeping with offline recovery
  ([91df1ba](https://github.com/rynfar/meridian/commit/91df1ba233593e53118c2e9184f5a13d1d0f8902))

### Bug Fixes

- **docker:** include the session bookkeeping maintenance CLI and verify migration, awaited cleanup and export in the
  runtime image.
- run native Claude Code backend sessions in the client working directory
  ([#1395](https://github.com/rynfar/meridian/pull/1395))
- probe SDK wrapper identity asynchronously with a bounded deadline
  ([#1394](https://github.com/rynfar/meridian/pull/1394))
- stop priority-routed generation when its parent client cancels or shuts down
  ([#1397](https://github.com/rynfar/meridian/pull/1397))
- apply OpenCode instructions after a primary-agent switch ([#1423](https://github.com/rynfar/meridian/issues/1423))
  ([5187ee2](https://github.com/rynfar/meridian/commit/5187ee293917896d90bf9829ee90daf3d9680b9a))
- deliver Responses input_file PDFs as document blocks
  ([acb8d39](https://github.com/rynfar/meridian/commit/acb8d390e4d764e5d2e7a9b7c60fb17df47c25dd))
- isolate client-owned passthrough from proxy-host settings and MCP discovery
  ([#1406](https://github.com/rynfar/meridian/issues/1406))
  ([90e9349](https://github.com/rynfar/meridian/commit/90e934976d760e9c3af68c2c0eccffdb8a6fd061))
- keep consecutive user messages in the current turn
  ([a2c19df](https://github.com/rynfar/meridian/commit/a2c19dfa23d9d8586a1d9f286c5467a381052595))
- **opencode:** skip the Claude Code preset for one-shot title and summary requests
  ([#1428](https://github.com/rynfar/meridian/issues/1428))
  ([19ff3bc](https://github.com/rynfar/meridian/commit/19ff3bcac167cdcbbd91a6f79f7af07605a0ad99))
- reject unreadable account session copies before resume
  ([3248387](https://github.com/rynfar/meridian/commit/32483870992ce3f953322cf6c1bf9bbdaede2469))
- **session:** await ordered cache cleanup with immediate memory reset
  ([#1433](https://github.com/rynfar/meridian/issues/1433))
  ([dcc1b8c](https://github.com/rynfar/meridian/commit/dcc1b8c9d78738217aaf4633659704db9b06bd11))
- stop client reminder discovery at non-text content
  ([ea4c6a6](https://github.com/rynfar/meridian/commit/ea4c6a6f494b5a8897f31f76033bd60a8ec343a6))

Distribution: **npm1.85.0 (`latest`) and Docker1.85.0/1.85 are published and verified**. Docker supports linux/amd64 and
linux/arm64. A fresh registry install passed the actual tool/history/cache and awaited-cleanup flow using its installed
Claude CLI2.1.306.

Mac desktop downloads remain unavailable while the owner-deferred Apple notarization credentials are addressed.

[Reproducible validation, publication recovery, integrity/provenance and installed behavior](https://github.com/rynfar/meridian/blob/d063274e0e17e3a251927e3da7334da8781e592b/docs/maintenance/evidence/release-1.85.0-20261021/DELIVERED.md).

## [1.84.0](https://github.com/rynfar/meridian/compare/meridian-v1.83.1...meridian-v1.84.0) (2026-10-19)

### Features

- **profiles:** ?provider= links open / and /profiles on given provider chips
  ([#1411](https://github.com/rynfar/meridian/issues/1411))
  ([58d9dd8](https://github.com/rynfar/meridian/commit/58d9dd8c002cc9f63e966a92770c66bd908f27b5))

### Bug Fixes

- warn at startup that Bun-hosted requests may continue after client cancellation; identify the tested Bun versions and
  Node launch alternatives ([#1398](https://github.com/rynfar/meridian/pull/1398))
  ([70b5af1](https://github.com/rynfar/meridian/commit/70b5af12a7ab72840d023206e310f931afd5635a))
- forward mid-stream errors on OpenAI chat completions streams ([#1407](https://github.com/rynfar/meridian/issues/1407))
  ([6c241a8](https://github.com/rynfar/meridian/commit/6c241a897bdc7ffe4c233d32270a17402b3528a0))

## [1.83.1](https://github.com/rynfar/meridian/compare/meridian-v1.83.0...meridian-v1.83.1) (2026-10-16)

### Bug Fixes

- advertise native Opus and Fable context on Pro ([#1358](https://github.com/rynfar/meridian/issues/1358))
  ([29a2467](https://github.com/rynfar/meridian/commit/29a24675673b6951c6645548f59d301e53300702))
- preserve context overflow signals for client compaction ([#1388](https://github.com/rynfar/meridian/issues/1388))
  ([f13f413](https://github.com/rynfar/meridian/commit/f13f413299bf95beecc832b437d19a37150186f7))
- **profiles:** backfill missing Team seat tiers during token refresh
  ([#1329](https://github.com/rynfar/meridian/issues/1329))
  ([0e0adce](https://github.com/rynfar/meridian/commit/0e0adce6ad33626e61bee6fb63dcfb4810e8aa1c))
- **profiles:** clear stale routing exhaustion and spent state on re-auth or refresh
  ([#1392](https://github.com/rynfar/meridian/issues/1392))
  ([458bba7](https://github.com/rynfar/meridian/commit/458bba70002ebaafc82ab12e69cd2d4ab9ebc7f0))
- renew the OAuth usage token before expiry and after a run of 429s
  ([#1389](https://github.com/rynfar/meridian/issues/1389))
  ([dfe264d](https://github.com/rynfar/meridian/commit/dfe264daf2bca18fcc426e4e1268987ea166c427))

## [1.83.0](https://github.com/rynfar/meridian/compare/meridian-v1.82.0...meridian-v1.83.0) (2026-10-15)

### Features

- **profiles:** track each login's lifetime and say when it needs renewing
  ([#1260](https://github.com/rynfar/meridian/issues/1260))
  ([5c8a942](https://github.com/rynfar/meridian/commit/5c8a9425a8116a8dfe0e55b8ce57bcab53e52084))
- serve GPT models from ChatGPT subscriptions ([#1377](https://github.com/rynfar/meridian/issues/1377))
  ([282254e](https://github.com/rynfar/meridian/commit/282254e0581cec0c42e160ff0540600fecc29bfe))

### Bug Fixes

- **claude-code:** isolate interactive session-title and first-caption side calls
  ([#1381](https://github.com/rynfar/meridian/issues/1381))
  ([626a175](https://github.com/rynfar/meridian/commit/626a175165c5295fb2a4de42023d6f9117f18f1e))
- default thinking display to summarized under Thinking Passthrough
  ([#1374](https://github.com/rynfar/meridian/issues/1374))
  ([769f6b9](https://github.com/rynfar/meridian/commit/769f6b9c92b117d77da6fbc0d14a81e7ea12b60b))
- keep Antigravity prompts within agy's input step limit instead of losing the newest turn
  ([#1382](https://github.com/rynfar/meridian/issues/1382))
  ([72dd813](https://github.com/rynfar/meridian/commit/72dd81384bc79196e4dc68830a93c05c5ba0f5a1))
- **proxy:** clear session-turn watchdog when queued waiter cancels
  ([#1380](https://github.com/rynfar/meridian/issues/1380)) ([#1383](https://github.com/rynfar/meridian/issues/1383))
  ([2878599](https://github.com/rynfar/meridian/commit/2878599b70589f35fae904b8b1e68678d1693713))
- **proxy:** retain rollback UUIDs across managed forks ([#1371](https://github.com/rynfar/meridian/issues/1371)) and
  enable ToolSearch for deferred passthrough tools ([#1368](https://github.com/rynfar/meridian/issues/1368))
  ([#1386](https://github.com/rynfar/meridian/issues/1386))
  ([42352ed](https://github.com/rynfar/meridian/commit/42352edc995661a8650495c14b52bc48f20d5b81))
- recover passthrough tool calls the CLI rejects as unparseable JSON
  ([#1361](https://github.com/rynfar/meridian/issues/1361))
  ([e41b284](https://github.com/rynfar/meridian/commit/e41b28437e0ac6a5ea4442e8f7c26b9af61dc99f))
- route streamed OpenAI tool arguments by content block ([#1376](https://github.com/rynfar/meridian/issues/1376))
  ([7c935a4](https://github.com/rynfar/meridian/commit/7c935a407d3505a1078a9cc4d8748abf907149ae))

## [1.82.0](https://github.com/rynfar/meridian/compare/meridian-v1.81.0...meridian-v1.82.0) (2026-10-14)

### Features

- configure Antigravity conversation idle retention independently
  ([#1356](https://github.com/rynfar/meridian/issues/1356))
  ([b68710f](https://github.com/rynfar/meridian/commit/b68710f057a3bbdb4e01d650c0bd94b62247eea7))
- fail readiness while Anthropic is unreachable from the host ([#1232](https://github.com/rynfar/meridian/issues/1232))
  ([0559c55](https://github.com/rynfar/meridian/commit/0559c554d1efb320fda1a7741812f0fe83a9e42d))
- POST /drain holds new requests so a restart can find nothing in flight
  ([#1224](https://github.com/rynfar/meridian/issues/1224))
  ([09ae931](https://github.com/rynfar/meridian/commit/09ae9316f2a1602bcdcbd43665465be2604c3f3c))

### Bug Fixes

- **claude-code:** keep progress captions and session-state calls out of working sessions
  ([#1292](https://github.com/rynfar/meridian/issues/1292))
  ([cbed8fa](https://github.com/rynfar/meridian/commit/cbed8faaae0d6521e26cdc56beb7b71508c27a18))
- **claude-code:** key each Agent-tool subagent apart from its parent session
  ([#1231](https://github.com/rynfar/meridian/issues/1231))
  ([84e161b](https://github.com/rynfar/meridian/commit/84e161b9c12478bbc4f568c0d7e928ea90150fe7))
- hand CLI-rejected undeclared tool calls to the client ([#1373](https://github.com/rynfar/meridian/issues/1373))
  ([8d447ea](https://github.com/rynfar/meridian/commit/8d447ea35284b49edf2bbf9f569c31e08fb4788b))
- isolate Polytoken parent, child, and native title conversations
  ([#1343](https://github.com/rynfar/meridian/issues/1343))
  ([a48a849](https://github.com/rynfar/meridian/commit/a48a84982453d3b4748ddbdf566455597e13c836))
- **passthrough:** stop a lifted turn budget at the forwarded tool batch
  ([#1370](https://github.com/rynfar/meridian/issues/1370))
  ([431ec20](https://github.com/rynfar/meridian/commit/431ec2014db53018e07711643142fd38abfbe47f))
- **plugins:** read plugins.json from the config directory ([#1360](https://github.com/rynfar/meridian/issues/1360))
  ([58c4126](https://github.com/rynfar/meridian/commit/58c4126c343e924afae6023c90f7fb0565d31130))
- preserve healthy streaming turns through queueing and tool generation
  ([#1344](https://github.com/rynfar/meridian/issues/1344))
  ([8edccd7](https://github.com/rynfar/meridian/commit/8edccd790f56fdee72a20b71337eef8ab6dec1ed))
- preserve Home Manager environment values through systemd ([#1353](https://github.com/rynfar/meridian/issues/1353))
  ([506a811](https://github.com/rynfar/meridian/commit/506a811d319184381164dab5995703cbcd5b9906))
- preserve passthrough tools across overlapping SDK queries ([#1349](https://github.com/rynfar/meridian/issues/1349))
  ([3f5f4f8](https://github.com/rynfar/meridian/commit/3f5f4f81cd2205ebd62381d8c574d6a6f9ded2d9))
- prevent historical image amplification during replay ([#1351](https://github.com/rynfar/meridian/issues/1351))
  ([a8a214b](https://github.com/rynfar/meridian/commit/a8a214bfc53784c3e87456447ae9a327be6a70b2))
- report the actual Extra Usage refusal to clients ([#1346](https://github.com/rynfar/meridian/issues/1346))
  ([16fac4c](https://github.com/rynfar/meridian/commit/16fac4c6b4b95a97f7dbb7ff4d00946d5e3aa06f))
- resume a tool checkpoint settled as per-call echo/result pairs
  ([#1201](https://github.com/rynfar/meridian/issues/1201))
  ([fa4266e](https://github.com/rynfar/meridian/commit/fa4266e16e0339bc86c36db249bc20432c24c648))
- resume OpenCode checkpoints after instruction updates ([#1354](https://github.com/rynfar/meridian/issues/1354))
  ([fa90c9a](https://github.com/rynfar/meridian/commit/fa90c9aaf1e99d5fbd69f6725ce8be0dcc3cfff3))
- retain priority failover across SSE keepalives ([#1350](https://github.com/rynfar/meridian/issues/1350))
  ([736e9fd](https://github.com/rynfar/meridian/commit/736e9fd6162ebd8cadbfbcd687dfec2c7acdc129))
- **session:** isolate Claude Code auto-mode classifier requests from session resume
  ([#1211](https://github.com/rynfar/meridian/issues/1211))
  ([eb1f462](https://github.com/rynfar/meridian/commit/eb1f4621178bdd035cfa31262ff2ff83122fa06b))
- **session:** join original SDK pipes and reserve escalation time
  ([#1334](https://github.com/rynfar/meridian/issues/1334))
  ([0d12f6a](https://github.com/rynfar/meridian/commit/0d12f6a11f52f78bdb8760a5b16f29acea4bb8a7))
- **session:** let auxiliary replays reuse their cached prefix ([#1297](https://github.com/rynfar/meridian/issues/1297))
  ([74ee967](https://github.com/rynfar/meridian/commit/74ee96752564276293fad208004881dc2dacea1d))
- synchronize npm lock with the supported Claude Code floor ([#1355](https://github.com/rynfar/meridian/issues/1355))
  ([fb5854b](https://github.com/rynfar/meridian/commit/fb5854be5be50bb5abad95d1eb955ca881d3dbc8))
- treat Sonnet 5+ as a native 1M-context model ([#1213](https://github.com/rynfar/meridian/issues/1213))
  ([55edbcc](https://github.com/rynfar/meridian/commit/55edbcc35f1b008628967b07a05b632dc47063df))

## [1.81.0](https://github.com/rynfar/meridian/compare/meridian-v1.80.0...meridian-v1.81.0) (2026-10-12)

### Features

- allow opt-in Home Manager service environment isolation ([#1320](https://github.com/rynfar/meridian/issues/1320))
  ([aee79ae](https://github.com/rynfar/meridian/commit/aee79ae3966b8b1d32f8d2a7fde3ec01f7ec2686))
- choose the Claude Code executable for subsequent turns ([#1321](https://github.com/rynfar/meridian/issues/1321))
  ([0d86379](https://github.com/rynfar/meridian/commit/0d86379b42cf6ad26979d146c755eb858553d1f0))
- **models:** support Claude Haiku 5.5 ([#1337](https://github.com/rynfar/meridian/issues/1337))
  ([4dfdfe4](https://github.com/rynfar/meridian/commit/4dfdfe4e215de13ca71040dc3714d61ebeada384))

### Bug Fixes

- **auth:** finish slow checks without blocking health callers ([#1300](https://github.com/rynfar/meridian/issues/1300))
  ([30c738d](https://github.com/rynfar/meridian/commit/30c738d77d5e7839577ebc5d144b74da4590e319))
- **auth:** record explicit Claude logout instead of cached login
  ([#1331](https://github.com/rynfar/meridian/issues/1331))
  ([85db81f](https://github.com/rynfar/meridian/commit/85db81fee02dc00e08f8d3bb9d910aecc8bc1124))
- avoid publishing identical transcript locators ([#1336](https://github.com/rynfar/meridian/issues/1336))
  ([e68b9bc](https://github.com/rynfar/meridian/commit/e68b9bcadd7597d16724a3655b7322cd02a965ad))
- **build:** retain source identity after fingerprint failure ([#1333](https://github.com/rynfar/meridian/issues/1333))
  ([109cf9e](https://github.com/rynfar/meridian/commit/109cf9e45ca26f63e8d247e5356f64c9feca4558))
- honor plugin message histories in SDK execution ([#1324](https://github.com/rynfar/meridian/issues/1324))
  ([cd55dd9](https://github.com/rynfar/meridian/commit/cd55dd9c94d39bea0dc009c8d011e6e352f42d3b))
- **profiles:** flag accounts that need a login on Profiles ([#1318](https://github.com/rynfar/meridian/issues/1318))
  ([74ee551](https://github.com/rynfar/meridian/commit/74ee5515cde58a4df03a48c0ca38abb20ccad648))
- **session:** deliver answered turns when lifecycle publication stalls
  ([097530c](https://github.com/rynfar/meridian/commit/097530c824c7c2096c82b89de85fd6550479b603))
- **telemetry:** preserve request rows across transient writer contention
  ([#1332](https://github.com/rynfar/meridian/issues/1332))
  ([6e510db](https://github.com/rynfar/meridian/commit/6e510dbcb7713997e0299a7f954ee73bb45ceae7))
- verify Antigravity paid-credit settings ([#1307](https://github.com/rynfar/meridian/issues/1307))
  ([ff260ea](https://github.com/rynfar/meridian/commit/ff260ea217072cf842f319c64d563e122f4d6964))

## [1.80.0](https://github.com/rynfar/meridian/compare/meridian-v1.79.0...meridian-v1.80.0) (2026-10-07)

### Features

- add browser account creation and re-authentication ([#1217](https://github.com/rynfar/meridian/issues/1217))
  ([93d6c5c](https://github.com/rynfar/meridian/commit/93d6c5c97daf9f21778cf5e6ecf90f12d53f40cb))
- certify local builds and show runtime provenance ([#1225](https://github.com/rynfar/meridian/issues/1225))
  ([bd00c16](https://github.com/rynfar/meridian/commit/bd00c164d198a368956c79658897a6360a0cd5ea))
- expose loopback client HTTP activity per upstream ([#1218](https://github.com/rynfar/meridian/issues/1218))
  ([310dd95](https://github.com/rynfar/meridian/commit/310dd95698b27484ff5bc0feb88f59f365ef58c0))
- make update checks opt-in and display running version ([#1227](https://github.com/rynfar/meridian/issues/1227))
  ([3cb65df](https://github.com/rynfar/meridian/commit/3cb65df0cc4cd9ee825417e393fc8a17df7b1bb3))
- **profiles:** find and link accounts without changing routing
  ([#1207](https://github.com/rynfar/meridian/issues/1207))
  ([4c5e602](https://github.com/rynfar/meridian/commit/4c5e602e2640348a0fa32668e30e2e621eea700c))
- report opt-in crashes with scrubbed errors and preserved runtime policy
  ([#1206](https://github.com/rynfar/meridian/issues/1206))
  ([cc74cd2](https://github.com/rynfar/meridian/commit/cc74cd2dd65ec3a246512179fc7958a79a1bccd6))
- show hostname in the shared header when enabled ([#1268](https://github.com/rynfar/meridian/issues/1268))
  ([3afca1f](https://github.com/rynfar/meridian/commit/3afca1f5a0d51d74f8c7437b90f43d5686cf4163))
- support wide layouts and readable phone pages ([#1255](https://github.com/rynfar/meridian/issues/1255))
  ([240287e](https://github.com/rynfar/meridian/commit/240287e809cb57f675e7919de76f6d867a3d3352))

### Bug Fixes

- accept larger Antigravity client tool catalogs ([#1253](https://github.com/rynfar/meridian/issues/1253))
  ([e2b0966](https://github.com/rynfar/meridian/commit/e2b09669b9140ba0eb8ebbec54cc504907e82cad))
- **claude-code:** accept interactive thinking display requests
  ([#1249](https://github.com/rynfar/meridian/issues/1249))
  ([67a19e5](https://github.com/rynfar/meridian/commit/67a19e50c743942ab0ed62d340d1caf143c6140b))
- deliver captured tools from capped nonstreamed turns ([#1296](https://github.com/rynfar/meridian/issues/1296))
  ([133bb91](https://github.com/rynfar/meridian/commit/133bb918e02c7cf3a3a2ed4fb212df47a1c6895b))
- **header:** keep separators outside link underlines ([#1264](https://github.com/rynfar/meridian/issues/1264))
  ([9d77d8e](https://github.com/rynfar/meridian/commit/9d77d8e282cb9c58d99b8962b900777e9f4b0803))
- **health:** refresh stale auth status without blocking probes
  ([#1203](https://github.com/rynfar/meridian/issues/1203))
  ([98c48c0](https://github.com/rynfar/meridian/commit/98c48c03ff65f0b8ce428c8b60718655c49f85dd))
- isolate API profile facts from unrelated OAuth credentials ([#1258](https://github.com/rynfar/meridian/issues/1258))
  ([f299fe0](https://github.com/rynfar/meridian/commit/f299fe06e72411b786380b5212edea79cd13966a))
- keep SDK pings from extending the upstream idle deadline ([#1209](https://github.com/rynfar/meridian/issues/1209))
  ([0f2a4a5](https://github.com/rynfar/meridian/commit/0f2a4a541b3b7b14022317ecd9ffe14c149b8f1d))
- keep slow Claude PATH installations during startup ([#1287](https://github.com/rynfar/meridian/issues/1287))
  ([ca6a5c0](https://github.com/rynfar/meridian/commit/ca6a5c0a4eddb87da52d83993f8f9e105712f0f6))
- **opencode:** preserve resume across transient prefill recovery
  ([#1248](https://github.com/rynfar/meridian/issues/1248))
  ([928bddc](https://github.com/rynfar/meridian/commit/928bddc42b684680bc58f31a0aab18034197e8f3))
- prefer usable operator-managed Claude installations ([#1250](https://github.com/rynfar/meridian/issues/1250))
  ([4170a8a](https://github.com/rynfar/meridian/commit/4170a8a7f30c98de99d411321158b41a71098b6f))
- preserve signed thinking in E41 assistant replay ([#1272](https://github.com/rynfar/meridian/issues/1272))
  ([d3be0c6](https://github.com/rynfar/meridian/commit/d3be0c628ee164d6bb41882c6fa0f9fe97b74a1e))
- prune superseded profile copies only with explicit opt-in ([#1235](https://github.com/rynfar/meridian/issues/1235))
  ([c0af34e](https://github.com/rynfar/meridian/commit/c0af34eaafefdd454fca1252ed5b9ae1b1f13e8f))
- publish SDK process gates asynchronously with bounded cleanup
  ([#1236](https://github.com/rynfar/meridian/issues/1236))
  ([e1f8bc4](https://github.com/rynfar/meridian/commit/e1f8bc473ba7a4dbbd643eaf6290e8ccc4e1f335))
- recover rejected client tools at the deferred turn budget ([#1208](https://github.com/rynfar/meridian/issues/1208))
  ([b4d2342](https://github.com/rynfar/meridian/commit/b4d23428ea6b7dd9d7f4878e3fd59ad92bcb4e9f))
- **session:** reuse unchanged store entries with safe immutable reads
  ([#1204](https://github.com/rynfar/meridian/issues/1204))
  ([2404eae](https://github.com/rynfar/meridian/commit/2404eae1eafbc530e472a0bf28b775f2b7956689))
- **settings:** contain pricing table overflow ([#1196](https://github.com/rynfar/meridian/issues/1196))
  ([c04a861](https://github.com/rynfar/meridian/commit/c04a861ba8a4fb71d105065afa9b73019d9985f4))
- **stream:** preserve queued model progress after proxy freezes
  ([#1241](https://github.com/rynfar/meridian/issues/1241))
  ([d573887](https://github.com/rynfar/meridian/commit/d57388724a242116f123ff75b88fd2be2846abe3))
- **ui:** keep account pages within mobile viewports and serve packaged icons
  ([#1205](https://github.com/rynfar/meridian/issues/1205))
  ([dedb555](https://github.com/rynfar/meridian/commit/dedb55564aedccb9e207167f4ae148aeac112e0d))

---

This PR was generated with [Release Please](https://github.com/googleapis/release-please). See
[documentation](https://github.com/googleapis/release-please#release-please).

## [1.79.0](https://github.com/rynfar/meridian/compare/meridian-v1.78.0...meridian-v1.79.0) (2026-09-29)

### Features

- polish menu-bar controls and account sign-in ([#1194](https://github.com/rynfar/meridian/issues/1194))
  ([e926bc7](https://github.com/rynfar/meridian/commit/e926bc70ea7ee294f6b9cd9eb962342219d9adbf))

## [1.78.0](https://github.com/rynfar/meridian/compare/meridian-v1.77.1...meridian-v1.78.0) (2026-09-28)

### Features

- support Claude Sonnet 5.5 ([#1188](https://github.com/rynfar/meridian/issues/1188))
  ([bb6da1a](https://github.com/rynfar/meridian/commit/bb6da1a173b6b65577a6d5cbb36b2ef09e228971))

### Bug Fixes

- **replay:** bound fresh replays to the model's context window
  ([#1183](https://github.com/rynfar/meridian/issues/1183))
  ([4e845f2](https://github.com/rynfar/meridian/commit/4e845f29f800283dc21b2c0c24f156961b6fb680))
- **replay:** render client tool-change blocks in structured replay
  ([#1180](https://github.com/rynfar/meridian/issues/1180))
  ([e8e7443](https://github.com/rynfar/meridian/commit/e8e74434a395e32314a5664cc867e39892f10127))
- resume interrupted OpenCode checkpoint safely ([#1166](https://github.com/rynfar/meridian/issues/1166))
  ([7e157aa](https://github.com/rynfar/meridian/commit/7e157aa24421c91dbc47fa520058f6d268ae121e))
- **sanitize:** keep OpenCode skill_content in user text ([#1182](https://github.com/rynfar/meridian/issues/1182))
  ([26c41f9](https://github.com/rynfar/meridian/commit/26c41f9f09806db9c95fa2805b642983b3c059f1))
- **session:** defer transcript cleanup instead of refusing a turn
  ([#1179](https://github.com/rynfar/meridian/issues/1179))
  ([074c44b](https://github.com/rynfar/meridian/commit/074c44b8f116fa546e6c18df28292492c5a85b2d))
- **windows:** hide the console for the claude auth status probe
  ([#1181](https://github.com/rynfar/meridian/issues/1181))
  ([2a502b7](https://github.com/rynfar/meridian/commit/2a502b7a7ba9c49384343f5a1391192f17603404))

## [1.77.1](https://github.com/rynfar/meridian/compare/meridian-v1.77.0...meridian-v1.77.1) (2026-09-26)

### Bug Fixes

- separate lifecycle admission from external lock deadlines ([#1159](https://github.com/rynfar/meridian/issues/1159))
  ([da28f1e](https://github.com/rynfar/meridian/commit/da28f1e81fc3a0c9b0e8abe159a9e0153d88534f))

## [1.76.6](https://github.com/rynfar/meridian/compare/meridian-v1.76.5...meridian-v1.76.6) (2026-09-25)

### Bug Fixes

- launch Windows SDK gate with Node for OpenCode V2 ([#1153](https://github.com/rynfar/meridian/issues/1153))
  ([c6372b3](https://github.com/rynfar/meridian/commit/c6372b3a1551f3029e772c73b8346104b85426be))

## [1.76.5](https://github.com/rynfar/meridian/compare/meridian-v1.76.4...meridian-v1.76.5) (2026-09-24)

### Bug Fixes

- support released OpenCode V2 host ([#1148](https://github.com/rynfar/meridian/issues/1148))
  ([1a5e1a2](https://github.com/rynfar/meridian/commit/1a5e1a2b43311527650fc834d7d777abc5620141))

## [1.76.1](https://github.com/rynfar/meridian/compare/meridian-v1.76.0...meridian-v1.76.1) (2026-09-23)

### Bug Fixes

- preserve headerless grants across result suffixes
  ([af0a73a](https://github.com/rynfar/meridian/commit/af0a73a9c6cb1ad55dd2734bfcbe2a5c151040f8))
- preserve rejected tool grants for headerless Pi
  ([b368d97](https://github.com/rynfar/meridian/commit/b368d97be15bc2943a806455d2c3f610edd92a7b))

## [1.74.0](https://github.com/rynfar/meridian/compare/meridian-v1.73.0...meridian-v1.74.0) (2026-09-20)

### Features

- add subscription-backed Antigravity runtime and provider UI ([#1074](https://github.com/rynfar/meridian/issues/1074))
  ([5f1bbf9](https://github.com/rynfar/meridian/commit/5f1bbf9810a9c75468542799141120e6829baa7c))

## [1.73.0](https://github.com/rynfar/meridian/compare/meridian-v1.72.0...meridian-v1.73.0) (2026-09-19)

### Features

- **auth:** log every property Anthropic returns during authentication
  ([#805](https://github.com/rynfar/meridian/issues/805), [#1083](https://github.com/rynfar/meridian/issues/1083))
  ([944e797](https://github.com/rynfar/meridian/commit/944e79719f459d083f57607599d8b7f8d0ad038f))
- **cli:** create profile when profile login names an unknown one
  ([#1061](https://github.com/rynfar/meridian/issues/1061))
  ([96a75ac](https://github.com/rynfar/meridian/commit/96a75ac5e7fcd83c80e66981fb37b1c6a30d245f))
- **cli:** print dashboard when port is already serving Meridian
  ([#1065](https://github.com/rynfar/meridian/issues/1065))
  ([a80a15e](https://github.com/rynfar/meridian/commit/a80a15e227b5f292b177c1ef31d6af3d876009ac))
- **dashboard:** dim and sort spent accounts on dashboard and desktop
  ([#776](https://github.com/rynfar/meridian/issues/776), [#777](https://github.com/rynfar/meridian/issues/777),
  [#1077](https://github.com/rynfar/meridian/issues/1077))
  ([f1bb2d5](https://github.com/rynfar/meridian/commit/f1bb2d5f0a0bf90a51dca4fb8df639ec6d81888e))
- **dev:** MERIDIAN_CREDENTIALS_READONLY, for a second instance on shared credentials
  ([#1064](https://github.com/rynfar/meridian/issues/1064))
  ([b7b820e](https://github.com/rynfar/meridian/commit/b7b820e9d5f42f1bff7693aa7b2cf8347a51024b))
- **health:** /livez and /readyz liveness and readiness probes ([#1072](https://github.com/rynfar/meridian/issues/1072))
  ([0d3d30c](https://github.com/rynfar/meridian/commit/0d3d30c24a9090db3b8db769a732f59ec824d78d))
- **profiles:** follow mode with active profile and roster adoption
  ([#782](https://github.com/rynfar/meridian/issues/782), [#806](https://github.com/rynfar/meridian/issues/806),
  [#1085](https://github.com/rynfar/meridian/issues/1085))
  ([dacc1b1](https://github.com/rynfar/meridian/commit/dacc1b1bbcf6b6d5c7b51f77a67e56a5f6a70af7))
- **profiles:** rename profile with alias redirect and desktop parity
  ([#841](https://github.com/rynfar/meridian/issues/841), [#1079](https://github.com/rynfar/meridian/issues/1079))
  ([fe9c69d](https://github.com/rynfar/meridian/commit/fe9c69d1e514fadd65e8fcbaf157b0336927d63f))
- **profiles:** reorder profile pool by drag or keyboard with desktop parity
  ([#775](https://github.com/rynfar/meridian/issues/775), [#1078](https://github.com/rynfar/meridian/issues/1078))
  ([2268eef](https://github.com/rynfar/meridian/commit/2268eef0532dec04aa734aee73a4a1b3e43d8192))
- **profiles:** say what plan an account is on, and how much usage it buys
  ([#803](https://github.com/rynfar/meridian/issues/803))
  ([ce68af8](https://github.com/rynfar/meridian/commit/ce68af8f8785087afaac054258e9d1eda2122185))
- **profiles:** show the organization an account belongs to, and its details on hover
  ([#822](https://github.com/rynfar/meridian/issues/822), [#1082](https://github.com/rynfar/meridian/issues/1082))
  ([7651b3e](https://github.com/rynfar/meridian/commit/7651b3ea8bfb2f7b57bc0d93720a60dfb785acf0))
- **proxy:** support OpenCode V2 beta-19271 and document beta host policy
  ([#1060](https://github.com/rynfar/meridian/issues/1060))
  ([303ce0d](https://github.com/rynfar/meridian/commit/303ce0d02137b6f703d7a036743257facf56ff1c))
- **routing:** say when an account is refusing, and route around it
  ([#1075](https://github.com/rynfar/meridian/issues/1075))
  ([a5596f2](https://github.com/rynfar/meridian/commit/a5596f25003beb8608f82f7bb4e485308ec146b3))
- **settings:** overhaul settings layout with routing first, harness tabs, and telemetry storage
  ([#778](https://github.com/rynfar/meridian/issues/778), [#779](https://github.com/rynfar/meridian/issues/779),
  [#849](https://github.com/rynfar/meridian/issues/849), [#1080](https://github.com/rynfar/meridian/issues/1080))
  ([1ff2c67](https://github.com/rynfar/meridian/commit/1ff2c678b8206d2e4fa4d8df7aebb5ef3e9e3259))
- **telemetry:** show route chain, refusal load, and retention in dashboard and desktop
  ([#1076](https://github.com/rynfar/meridian/issues/1076))
  ([cfe1303](https://github.com/rynfar/meridian/commit/cfe13038fa147acdc9585ca9b054522e6179a99f))
- **usage:** keep last good usage reading and mark cached facts
  ([#1071](https://github.com/rynfar/meridian/issues/1071))
  ([46c1056](https://github.com/rynfar/meridian/commit/46c105631c46b9f6b78abde2b199008fd55b291b))

### Bug Fixes

- **claude-code:** allow concurrent turn admission for headless sessions
  ([#1043](https://github.com/rynfar/meridian/issues/1043)) ([#1056](https://github.com/rynfar/meridian/issues/1056))
  ([189c12e](https://github.com/rynfar/meridian/commit/189c12eca5b428c6d15f30caf5f8ea82c1ac9a0b))
- **config:** make MERIDIAN_CONFIG_DIR relocate the directory, not one file in it
  ([#1066](https://github.com/rynfar/meridian/issues/1066))
  ([c07cefd](https://github.com/rynfar/meridian/commit/c07cefd4226ec3cbd1ccde5dd3176978c10b3ebd))
- **e2e:** guard against proxy teardown stragglers in opencode v2 package gate
  ([#1028](https://github.com/rynfar/meridian/issues/1028)) ([#1059](https://github.com/rynfar/meridian/issues/1059))
  ([fc12d2c](https://github.com/rynfar/meridian/commit/fc12d2cea1cca61004f6321d109e5e87763ac154))
- **errors:** recognize 'your extra usage' billing refusal phrasing
  ([#1054](https://github.com/rynfar/meridian/issues/1054))
  ([4a00fca](https://github.com/rynfar/meridian/commit/4a00fca5f5af73431bbf6fd3c8c995c4552994bd))
- **openai:** resume a session-keyed chat completions conversation instead of packing its history
  ([75d0c50](https://github.com/rynfar/meridian/commit/75d0c5072774bd33ba992a14ce923ecfec4d6430))
- **passthrough:** accept pi 0.85+ effort system messages in continuation validation
  ([#1057](https://github.com/rynfar/meridian/issues/1057))
  ([b973679](https://github.com/rynfar/meridian/commit/b9736798c55f066ee8a41a8cc7af60e80914ed39))
- **passthrough:** suppress scratchpad via prompt note instead of SESSION_KIND=bg
  ([#1049](https://github.com/rynfar/meridian/issues/1049))
  ([f432f0a](https://github.com/rynfar/meridian/commit/f432f0afc6078e722cbbd8cc91314676550bf172))
- **profiles:** persist and backfill account plan at headless login and refresh
  ([#1070](https://github.com/rynfar/meridian/issues/1070))
  ([85f87f7](https://github.com/rynfar/meridian/commit/85f87f740d5a2e54c2c6c87b200d160d69654f74))
- **profiles:** verify stored credential token and surface sign-in required in desktop
  ([#1069](https://github.com/rynfar/meridian/issues/1069))
  ([1cfd980](https://github.com/rynfar/meridian/commit/1cfd98054ff885b9bd1b07aae301961ffd97b662))
- **session:** recognize structured Environment CWD and strip reminder noise
  ([#1052](https://github.com/rynfar/meridian/issues/1052))
  ([54859ed](https://github.com/rynfar/meridian/commit/54859ed4800cd7c18bcc86ce61ad38fabf8f971a))

## Meridian Desktop · macOS preview

An optional desktop app for macOS on Apple Silicon, with native Liquid Glass, compact menu-bar controls, account
switching and usage limits, request/cache statistics, logs, plugin installation, and service version management.

- Download the **DMG** below and drag Meridian Desktop to Applications. A ZIP is also available.
- Downloads are Developer ID signed and Apple notarized. `SHA256SUMS.txt` and `BUILD-INFO.txt` identify the files and
  source commit.
- Connect an existing service or let the app manage an isolated installation. Headless npm, Docker and Nix usage remains
  supported.
- Native notifications are off by default; enabling them selects failed automatic service recovery. Other categories are
  optional.
- Linux and Windows desktop releases are planned. Desktop app updates currently use a new download; the Versions page
  manages the Meridian service.

## [1.72.0](https://github.com/rynfar/meridian/compare/meridian-v1.71.1...meridian-v1.72.0) (2026-09-18)

### Features

- add optional macOS desktop manager ([#1046](https://github.com/rynfar/meridian/issues/1046))
  ([4ab8cfc](https://github.com/rynfar/meridian/commit/4ab8cfc0a8973252920463e12bd1b7649b9ea9ff))

### Bug Fixes

- collect Windows sessions with the actual Node executor ([#1044](https://github.com/rynfar/meridian/issues/1044))
  ([4c9ebbb](https://github.com/rynfar/meridian/commit/4c9ebbb672cb378339c5f7e888d68dd425034fdb))
- **session:** take the bookkeeping off the request path ([#1036](https://github.com/rynfar/meridian/issues/1036))
  ([596a0d8](https://github.com/rynfar/meridian/commit/596a0d8363a88302e52f33841286e22d1c6177fc))

## [1.71.1](https://github.com/rynfar/meridian/compare/meridian-v1.71.0...meridian-v1.71.1) (2026-09-12)

### Bug Fixes

- **opencode:** admit a plugin-less client's concurrent turns instead of refusing them
  ([#1031](https://github.com/rynfar/meridian/issues/1031))
  ([2e118a9](https://github.com/rynfar/meridian/commit/2e118a92ba69e17b92637ee47e1c76f211cd25bd))

## [1.70.0](https://github.com/rynfar/meridian/compare/meridian-v1.69.0...meridian-v1.70.0) (2026-09-10)

### Features

- add Polytoken harness adapter ([#1010](https://github.com/rynfar/meridian/issues/1010))
  ([3db622f](https://github.com/rynfar/meridian/commit/3db622fa90fb261fe431916fbbd624a4fc55d1d5))
- discover Meridian models in OpenCode V2 ([#1004](https://github.com/rynfar/meridian/issues/1004))
  ([7028c69](https://github.com/rynfar/meridian/commit/7028c6979dca77e3d65c46c8b66cb1b421b942b8))

### Bug Fixes

- **errors:** classify a disabled subscription entitlement as billing
  ([#1012](https://github.com/rynfar/meridian/issues/1012))
  ([c3dc227](https://github.com/rynfar/meridian/commit/c3dc22791d71baffa3e1f91d93a1b3e4d9d62c91))

## [1.69.0](https://github.com/rynfar/meridian/compare/meridian-v1.68.0...meridian-v1.69.0) (2026-09-09)

### Features

- **messages:** honour the client's max_tokens, behind a flag ([#982](https://github.com/rynfar/meridian/issues/982))
  ([15529b1](https://github.com/rynfar/meridian/commit/15529b120b07aa8b493681986dd9b995f2294dbe))
- **session:** let an operator pin the host identity ([#987](https://github.com/rynfar/meridian/issues/987))
  ([b5f73ae](https://github.com/rynfar/meridian/commit/b5f73aeda59e6ec52118491ef6fc5e8bd41eef35))
- **telemetry:** let MERIDIAN_QUIET suppress the startup banner ([#993](https://github.com/rynfar/meridian/issues/993))
  ([0e773b5](https://github.com/rynfar/meridian/commit/0e773b56b4db4563f39cb05b18f221c964dbc977))

### Bug Fixes

- **codex:** keep auto-defer off for Codex requests ([#975](https://github.com/rynfar/meridian/issues/975))
  ([dabd969](https://github.com/rynfar/meridian/commit/dabd969b9685677a613e3b518be0100f6ac90604))
- **errors:** classify the per-tier refusal that ends in prose ([#974](https://github.com/rynfar/meridian/issues/974))
  ([94e88cf](https://github.com/rynfar/meridian/commit/94e88cf097ca32eb59005e7dd4007b810c1eca2f))
- **health:** refuse to serve, and say so, without a boot identity
  ([#985](https://github.com/rynfar/meridian/issues/985))
  ([264cfc3](https://github.com/rynfar/meridian/commit/264cfc3aac4964e98685b0b84ec43fa7d625c43a))
- **lineage:** name the block edit in the mismatch diagnostic ([#981](https://github.com/rynfar/meridian/issues/981))
  ([c3ea178](https://github.com/rynfar/meridian/commit/c3ea178b894f92a15da6b3625237230df4c47fc8))
- **passthrough:** arm the early-stop tracker on the adapter's own namespace
  ([#998](https://github.com/rynfar/meridian/issues/998))
  ([0538a98](https://github.com/rynfar/meridian/commit/0538a98b7ab0ec4e44b13880e609c8f578b3b1ad))
- **passthrough:** give each adapter its own client-tool namespace
  ([#983](https://github.com/rynfar/meridian/issues/983))
  ([99fc2d7](https://github.com/rynfar/meridian/commit/99fc2d7aea23dab18a4c79b2cc47d3cdb33b1a16))
- **passthrough:** keep a client tool named mcp__oc__* callable ([#969](https://github.com/rynfar/meridian/issues/969))
  ([282cbb0](https://github.com/rynfar/meridian/commit/282cbb0bd314b935195dc40bc209acb07131dfe0))
- **passthrough:** keep the Claude Code tool-loop exemption behind a gateway
  ([#995](https://github.com/rynfar/meridian/issues/995))
  ([7375351](https://github.com/rynfar/meridian/commit/7375351162e4166c85bb6469ddd2ab766283a4ef))
- **passthrough:** pin the auto-defer decision per session ([#991](https://github.com/rynfar/meridian/issues/991))
  ([68c0eca](https://github.com/rynfar/meridian/commit/68c0eca60a99f1f44ce066607d2041c5a5410bf9))
- **responses:** carry Codex namespace and custom tools through to Claude
  ([#976](https://github.com/rynfar/meridian/issues/976))
  ([907a00e](https://github.com/rynfar/meridian/commit/907a00ee80a076314965cad114628e8f529d537b))
- **responses:** keep a mid-conversation developer message out of the system prompt
  ([#978](https://github.com/rynfar/meridian/issues/978))
  ([4a031b9](https://github.com/rynfar/meridian/commit/4a031b97ff8e5aecdef7d006490ef9df22569a1d))
- **responses:** key a Codex turn by its thread, not the parent's cache key
  ([#977](https://github.com/rynfar/meridian/issues/977))
  ([03fe571](https://github.com/rynfar/meridian/commit/03fe5716526b206c934db9c9d32333634ce7daab))
- **session:** name the reason on every lineage divergence ([#994](https://github.com/rynfar/meridian/issues/994))
  ([ac8bd6c](https://github.com/rynfar/meridian/commit/ac8bd6c2c0fc06aa56e0fdd24e4d70063c600669))
- **session:** say when a session fingerprint has degraded ([#992](https://github.com/rynfar/meridian/issues/992))
  ([824bbbf](https://github.com/rynfar/meridian/commit/824bbbfa6805ba939057ca5321135adc306f9010))
- **setup:** ship a compiled OpenCode V1 plugin for Node-based hosts
  ([#988](https://github.com/rynfar/meridian/issues/988))
  ([d075cc7](https://github.com/rynfar/meridian/commit/d075cc7c896cff934e9a9d0d5e327e63b57a4968))

## [1.68.0](https://github.com/rynfar/meridian/compare/meridian-v1.67.0...meridian-v1.68.0) (2026-09-05)

### Features

- **openai:** support structured output via response_format ([#930](https://github.com/rynfar/meridian/issues/930))
  ([db9546c](https://github.com/rynfar/meridian/commit/db9546c908d4fa86cf2af0577da5c9703a9374f7))

### Bug Fixes

- classify CLI model incompatibility without false client errors
  ([3ce6a57](https://github.com/rynfar/meridian/commit/3ce6a57d6e2b3508342a216c7bba8e8af5158b6e))
- finish Claude Code reminder validation
  ([82164d2](https://github.com/rynfar/meridian/commit/82164d22ad8ad6fc9e76a7110eadfb61f55117cf))
- isolate concurrent Pi replays and committed tool caches
  ([04d1c93](https://github.com/rynfar/meridian/commit/04d1c93bf757b31c7cf48600812270005ce5bacf))
- preserve account attribution and SDK billing failover ([#961](https://github.com/rynfar/meridian/issues/961))
  ([1ae1810](https://github.com/rynfar/meridian/commit/1ae1810dc2a24250c4a3f4d21546b03e56b9b388)), closes
  [#829](https://github.com/rynfar/meridian/issues/829)
- preserve client context across proxy workdirs ([#959](https://github.com/rynfar/meridian/issues/959))
  ([288cc10](https://github.com/rynfar/meridian/commit/288cc105c8adecac12f340cbd33eb4ea14a58748))
- preserve fresh-request admission after passive retirement
  ([235c4ac](https://github.com/rynfar/meridian/commit/235c4ac23eb4089a7ce344004c15a4ab436a0102))
- preserve replay tool history and protect transcript publication
  ([6e2d24c](https://github.com/rynfar/meridian/commit/6e2d24ce47af8d595ca6eb854d029fadd896d199))
- preserve safe appended context and deliver resume deltas atomically
  ([9d28328](https://github.com/rynfar/meridian/commit/9d2832885686b20f9a09326d2ff22afddf12a06c))
- recover capped passthrough turns without hiding empty answers
  ([9d22324](https://github.com/rynfar/meridian/commit/9d223244000e97100488785770d84405f1bda598))
- repair passthrough arguments without weakening tool schemas
  ([4c67144](https://github.com/rynfar/meridian/commit/4c671447a5b19e731b62e2cf5fefd33520850982))
- replay revised passthrough turns with faithful checkpoints
  ([879f2be](https://github.com/rynfar/meridian/commit/879f2be97a3e62246d3e761899948d258d1ee863))
- replay undo histories that exceed the rollback boundary ([#939](https://github.com/rynfar/meridian/issues/939))
  ([4135922](https://github.com/rynfar/meridian/commit/41359222c5270dfec5dda74deacdbecebed1b70b))
- resume Claude Code reminders without losing history
  ([fb8f3a3](https://github.com/rynfar/meridian/commit/fb8f3a39c709196a7538075085e9606604e067d9))
- separate lineage hash domains and preserve result semantics
  ([5ba7c2b](https://github.com/rynfar/meridian/commit/5ba7c2b2bb7f3f7dc0adec3938ae7cb8ff618b79))
- stop repeated idle stalls across client retry policies ([#960](https://github.com/rynfar/meridian/issues/960))
  ([6365ae0](https://github.com/rynfar/meridian/commit/6365ae0ed5445fbf6ea5c89055919570a7c76406))
- support validated OpenCode beta plugin packages ([#958](https://github.com/rynfar/meridian/issues/958))
  ([cc179fa](https://github.com/rynfar/meridian/commit/cc179faf96df1adcae5d9ef0493c72c198867229))
- update vulnerable URI and HTTP dependencies
  ([cc4f761](https://github.com/rynfar/meridian/commit/cc4f76178d6d1af63788fc9937aeaef386147173))

## [1.66.0](https://github.com/rynfar/meridian/compare/meridian-v1.65.2...meridian-v1.66.0) (2026-08-31)

### Features

- cancel RLM subagent trees when the parent request aborts
  ([99bedee](https://github.com/rynfar/meridian/commit/99bedeec7b9d212e36e2dd560d860ca48690419f))
- cancel RLM subagent trees when the parent request aborts
  ([ad55c22](https://github.com/rynfar/meridian/commit/ad55c22b5e79ac963dec6a695eb05e9d56178c83)), closes
  [#902](https://github.com/rynfar/meridian/issues/902)
- emit Retry-After and scope [1m] rate-limit benching per session
  ([49e04d1](https://github.com/rynfar/meridian/commit/49e04d131a6b168986cef53b99780ef624a092ff))

### Bug Fixes

- **openai:** profile-aware model catalog, SSE keepalives, cached-token usage
  ([#914](https://github.com/rynfar/meridian/issues/914))
  ([a167bc1](https://github.com/rynfar/meridian/commit/a167bc1992b883787e33ae37b28fa9ecae8fe0f0))

## [1.65.2](https://github.com/rynfar/meridian/compare/meridian-v1.65.1...meridian-v1.65.2) (2026-08-31)

### Bug Fixes

- **errors:** classify org spend-limit refusals as rate limits ([#908](https://github.com/rynfar/meridian/issues/908))
  ([0fc79a7](https://github.com/rynfar/meridian/commit/0fc79a733539693d35773718315c55dc486b1361))

## [1.65.0](https://github.com/rynfar/meridian/compare/meridian-v1.64.0...meridian-v1.65.0) (2026-08-29)

### Features

- **routing:** add durable next-user-turn priority failback ([#897](https://github.com/rynfar/meridian/issues/897))
  ([2e51fdb](https://github.com/rynfar/meridian/commit/2e51fdb8e17eed5ff0e26ed0f926de449fe8106e))

### Bug Fixes

- **errors:** classify exhausted usage credits ([#890](https://github.com/rynfar/meridian/issues/890))
  ([099741d](https://github.com/rynfar/meridian/commit/099741dd7a341daa767b08e20649456c51675b62))

## [1.64.0](https://github.com/rynfar/meridian/compare/meridian-v1.63.0...meridian-v1.64.0) (2026-08-27)

### Features

- add OpenCode V2 beta compatibility ([#880](https://github.com/rynfar/meridian/issues/880))
  ([40a69c7](https://github.com/rynfar/meridian/commit/40a69c7ede68bc69a589575b599c520cb8dfa212))

## [1.62.7](https://github.com/rynfar/meridian/compare/meridian-v1.62.6...meridian-v1.62.7) (2026-08-20)

### Bug Fixes

- bench [1m] per profile after a rate limit instead of flapping back
  ([#863](https://github.com/rynfar/meridian/issues/863))
  ([0daa380](https://github.com/rynfar/meridian/commit/0daa3803fdca90488c2ae2fa4e0b0a0625d882fe))
- bound the per-session passthrough tool caches ([#864](https://github.com/rynfar/meridian/issues/864))
  ([96bda14](https://github.com/rynfar/meridian/commit/96bda147294971349a5378b53635f618d347ec19))
- preserve the passthrough checkpoint when the SDK stops at its turn cap
  ([#853](https://github.com/rynfar/meridian/issues/853))
  ([e599aaf](https://github.com/rynfar/meridian/commit/e599aafc348047e29dbf88dd87c5d504e9ccab4a))

### Performance

- stop billing the passthrough digest turn by capping maxTurns at 1
  ([#860](https://github.com/rynfar/meridian/issues/860))
  ([2c5b577](https://github.com/rynfar/meridian/commit/2c5b5776bdfe5e68530f9bb1f747393559d75967))

## [1.62.6](https://github.com/rynfar/meridian/compare/meridian-v1.62.5...meridian-v1.62.6) (2026-08-19)

### Bug Fixes

- give OpenCode's internal agents their own session key ([#848](https://github.com/rynfar/meridian/issues/848))
  ([7ce5345](https://github.com/rynfar/meridian/commit/7ce5345912b61307e3f734b4ee7538cb327597eb))

## [1.62.5](https://github.com/rynfar/meridian/compare/meridian-v1.62.4...meridian-v1.62.5) (2026-08-17)

### Bug Fixes

- route native subagents to base model tiers ([#839](https://github.com/rynfar/meridian/issues/839))
  ([91aeaf5](https://github.com/rynfar/meridian/commit/91aeaf56d6d220a4cd01fc0bfebe5dfd486e7b90))

## [1.62.3](https://github.com/rynfar/meridian/compare/meridian-v1.62.2...meridian-v1.62.3) (2026-08-17)

### Bug Fixes

- **concurrency:** follow env changes for the shared SDK semaphore budget
  ([e40ff28](https://github.com/rynfar/meridian/commit/e40ff2853732b2853bfc28bbf85064fda0f9959f))

## [1.62.1](https://github.com/rynfar/meridian/compare/meridian-v1.62.0...meridian-v1.62.1) (2026-08-15)

### Bug Fixes

- **concurrency:** stop internal dispatch hops from taking a second queue slot
  ([#813](https://github.com/rynfar/meridian/issues/813))
  ([32ccab8](https://github.com/rynfar/meridian/commit/32ccab8a33ab2535cad529a1cf430187cb87caf2))
- **passthrough:** stop announcing a truncated turn as a clean finish
  ([#801](https://github.com/rynfar/meridian/issues/801))
  ([7c83f2b](https://github.com/rynfar/meridian/commit/7c83f2b10ff5c8dc4ed62ca96f12c1985570329d))
- **plugins:** derive the known-adapter list from the registry ([#814](https://github.com/rynfar/meridian/issues/814))
  ([226232d](https://github.com/rynfar/meridian/commit/226232d573b060c5a19f6eac38286e7f0bdd6137))
- **session:** retry a refused resume before abandoning the session
  ([#811](https://github.com/rynfar/meridian/issues/811))
  ([cb6fe0c](https://github.com/rynfar/meridian/commit/cb6fe0c6bff5188ab7e089d8bd481a62d0f719c0))

## [1.61.0](https://github.com/rynfar/meridian/compare/meridian-v1.60.0...meridian-v1.61.0) (2026-08-11)

### Features

- Hermes Agent integration example plugin + docs ([#762](https://github.com/rynfar/meridian/issues/762))
  ([8b789e4](https://github.com/rynfar/meridian/commit/8b789e4e491c31ec79737cb18dd9c79666496f20))

### Bug Fixes

- **errors:** recognize the CLI's other limit wordings ([#788](https://github.com/rynfar/meridian/issues/788))
  ([697a618](https://github.com/rynfar/meridian/commit/697a61881dc85bffc237be57f0d2cd5c08ac5a98))
- keep Jcode chat sessions cache-affine ([#784](https://github.com/rynfar/meridian/issues/784))
  ([3bdc7d0](https://github.com/rynfar/meridian/commit/3bdc7d0f973610246771b683b9960ab44a662641))
- **passthrough:** never leave a passthrough continuation unanswered
  ([#793](https://github.com/rynfar/meridian/issues/793))
  ([2852159](https://github.com/rynfar/meridian/commit/28521591060c368a0fc1ce48f7ecd90da675a5f3))
- **quota:** back off OAuth usage rate limits ([#785](https://github.com/rynfar/meridian/issues/785))
  ([128d87d](https://github.com/rynfar/meridian/commit/128d87df0502ffca947a85b114d022638e7db764))
- **quota:** distinguish a rate-limited usage fetch from a missing token
  ([#786](https://github.com/rynfar/meridian/issues/786))
  ([d82da9f](https://github.com/rynfar/meridian/commit/d82da9fbf9ec008278f3b257d33496f8df0ca679))
- **usage:** report why a usage fetch failed instead of calling every failure no_token
  ([#789](https://github.com/rynfar/meridian/issues/789))
  ([7c8d2b4](https://github.com/rynfar/meridian/commit/7c8d2b414edf46b670f99f08c341b4c2b889e580))

> ### ⚠️ Behaviour change: claude.ai connectors are now off by default
>
> If your claude.ai account has connectors attached (Drive, Gmail, Calendar), they previously loaded for any adapter
> **not** in passthrough mode. As of 1.60.0 they require an explicit opt-in at `/settings` → **claude.ai Connectors**.
>
> **Affected:** `cherry`, `droid`, and any deployment running `MERIDIAN_PASSTHROUGH=0`. **Not affected:** `opencode` and
> other passthrough-default adapters — connectors were already disabled for them.
>
> Nothing errors when this bites. The model simply no longer has the tool and answers as though the data were
> unavailable, so a lost capability is easy to misread as the model being unhelpful. See
> [claude.ai connectors](https://github.com/rynfar/meridian/blob/main/docs/configuration.md#claudeai-connectors).

## [1.60.0](https://github.com/rynfar/meridian/compare/meridian-v1.59.0...meridian-v1.60.0) (2026-08-04)

### Features

- gate claude.ai connectors behind an opt-in flag ([#759](https://github.com/rynfar/meridian/issues/759))
  ([370c286](https://github.com/rynfar/meridian/commit/370c286cbfbaa2e31dafa2a8222bd344944a4766))

### Bug Fixes

- don't treat transport metadata as a system instruction ([#758](https://github.com/rynfar/meridian/issues/758))
  ([59931d0](https://github.com/rynfar/meridian/commit/59931d0e09e2c1f51a33064bfa433cc2db785583))

## [1.59.0](https://github.com/rynfar/meridian/compare/meridian-v1.58.3...meridian-v1.59.0) (2026-08-04)

### Features

- add webFetchPreflight toggle, scoped to the adapter it affects ([#752](https://github.com/rynfar/meridian/issues/752))
  ([e2aa19f](https://github.com/rynfar/meridian/commit/e2aa19ff77f7695dffaf959e4fc7da3da1b73a9b)), closes
  [#748](https://github.com/rynfar/meridian/issues/748)
- quiet the subprocess's non-essential outbound traffic ([#757](https://github.com/rynfar/meridian/issues/757))
  ([63a5301](https://github.com/rynfar/meridian/commit/63a530151da0909dba061ff6d6c61c13b53e2d90))

## [1.58.3](https://github.com/rynfar/meridian/compare/meridian-v1.58.2...meridian-v1.58.3) (2026-08-03)

### Bug Fixes

- **cwd:** use the client's directory as the SDK cwd when it exists locally
  ([#746](https://github.com/rynfar/meridian/issues/746))
  ([f16e2a6](https://github.com/rynfar/meridian/commit/f16e2a6846be834cdddceb1756713ccc27f91d35)), closes
  [#744](https://github.com/rynfar/meridian/issues/744)
- **passthrough:** defer early stop while a tool_use block is still streaming
  ([#745](https://github.com/rynfar/meridian/issues/745))
  ([46e55dc](https://github.com/rynfar/meridian/commit/46e55dce5234e858710459c94462c4add371f87d)), closes
  [#742](https://github.com/rynfar/meridian/issues/742)
- **pi:** read the session identity OMP carries in metadata.user_id
  ([#747](https://github.com/rynfar/meridian/issues/747))
  ([e41019b](https://github.com/rynfar/meridian/commit/e41019bd4c5a16625cd5d2105529c68915395f57)), closes
  [#734](https://github.com/rynfar/meridian/issues/734)
- register claude-code transforms so tool calls pass through ([#743](https://github.com/rynfar/meridian/issues/743))
  ([94ba52f](https://github.com/rynfar/meridian/commit/94ba52fb388728b7f36250ece0391e00a7316493))
- **sanitize:** stop a self-closing tag swallowing text up to the next paired tag
  ([#736](https://github.com/rynfar/meridian/issues/736))
  ([0f20bfd](https://github.com/rynfar/meridian/commit/0f20bfdfc0075546fd9933250b46cb525acb4f1a)), closes
  [#722](https://github.com/rynfar/meridian/issues/722)
- **sanitize:** strip Meridian's own markers from assistant content on replay
  ([#738](https://github.com/rynfar/meridian/issues/738))
  ([f19cf48](https://github.com/rynfar/meridian/commit/f19cf4834e9252cc27e0487dbce9dbc0a8ad754c)), closes
  [#724](https://github.com/rynfar/meridian/issues/724)

## [1.58.2](https://github.com/rynfar/meridian/compare/meridian-v1.58.1...meridian-v1.58.2) (2026-07-30)

### Bug Fixes

- **adapters:** stop x-session-affinity misrouting Crush to the OpenCode adapter
  ([#733](https://github.com/rynfar/meridian/issues/733))
  ([1878ef8](https://github.com/rynfar/meridian/commit/1878ef86aedac17b88b6d342b4dffa1cc112e2cd))
- **errors:** target the extended-context hint at the tier that failed
  ([#730](https://github.com/rynfar/meridian/issues/730))
  ([a453f66](https://github.com/rynfar/meridian/commit/a453f669aabfb260c6f666fcc9975dd0be653b26)), closes
  [#716](https://github.com/rynfar/meridian/issues/716)
- **routing:** normalize SDK reset timestamps to epoch milliseconds
  ([#727](https://github.com/rynfar/meridian/issues/727))
  ([0660815](https://github.com/rynfar/meridian/commit/06608151e99cb9198cb14fadca359e7b9835d63c)), closes
  [#708](https://github.com/rynfar/meridian/issues/708)
- **routing:** skip OAuth usage refinement for non-claude-max profiles
  ([#729](https://github.com/rynfar/meridian/issues/729))
  ([8610d20](https://github.com/rynfar/meridian/commit/8610d20865d18749e9a8ddec9ef03fa047100004)), closes
  [#699](https://github.com/rynfar/meridian/issues/699)
- **session:** ignore thinking blocks in the lineage hash ([#731](https://github.com/rynfar/meridian/issues/731))
  ([5c419bd](https://github.com/rynfar/meridian/commit/5c419bd19c20187f865dec9c26105f7a52d1f32d)), closes
  [#710](https://github.com/rynfar/meridian/issues/710)

## [1.58.1](https://github.com/rynfar/meridian/compare/meridian-v1.58.0...meridian-v1.58.1) (2026-07-29)

### Bug Fixes

- **query:** correct the preset's false gitStatus provenance claim
  ([#726](https://github.com/rynfar/meridian/issues/726))
  ([8ce601b](https://github.com/rynfar/meridian/commit/8ce601babef481a4d168367cb14cb6586f3d4824)), closes
  [#694](https://github.com/rynfar/meridian/issues/694)
- **sanitize:** make &lt;thinking&gt; stripping opt-in ([#721](https://github.com/rynfar/meridian/issues/721))
  ([15f6eb5](https://github.com/rynfar/meridian/commit/15f6eb5c10689d28e136be8e947b86decd3797ff))

## [1.57.1](https://github.com/rynfar/meridian/compare/meridian-v1.57.0...meridian-v1.57.1) (2026-07-28)

### Bug Fixes

- give keyless conversations priority-pool affinity ([#704](https://github.com/rynfar/meridian/issues/704))
  ([fcec079](https://github.com/rynfar/meridian/commit/fcec079e2f519de7dd65f553941835a765cf3aac))
- make postinstall script Windows-portable
  ([ac8244b](https://github.com/rynfar/meridian/commit/ac8244bdf642618070917511363cd659bdc2a6f0))
- make postinstall script Windows-portable
  ([379e0c9](https://github.com/rynfar/meridian/commit/379e0c9d118c063452715f805a0d65e8c641b3e5))
- replay stale session histories safely + lineage safety harness ([#705](https://github.com/rynfar/meridian/issues/705))
  ([9aa8aff](https://github.com/rynfar/meridian/commit/9aa8affb07ce5c4e051a496efc5379eb9be0b456))
- **responses:** harden typeless-item handling against malformed input
  ([3c94acd](https://github.com/rynfar/meridian/commit/3c94acd40a6b82e4d68010da4ee892e2b145184b))
- **responses:** treat input items without a type as messages
  ([013f85d](https://github.com/rynfar/meridian/commit/013f85d48a30a5b396601eba24c9dc87a04739ca))
- **responses:** treat input items without a type as messages
  ([c8a37d0](https://github.com/rynfar/meridian/commit/c8a37d01437679bc66e433801fcd5d7785b57782))
- scope rate-limit store per profile so priority cooldowns use the right account's reset
  ([#697](https://github.com/rynfar/meridian/issues/697))
  ([1cd557c](https://github.com/rynfar/meridian/commit/1cd557c442025cf7ac003c0c79f05d0797dd47a6))
- **session:** bound modified-continuation resume so stale lineage replays fresh
  ([6b61e66](https://github.com/rynfar/meridian/commit/6b61e66ac2bce14364b435d5d9bc80e9bcaf88f5))
- **session:** bound modified-continuation resume so stale lineage replays fresh
  ([141eab5](https://github.com/rynfar/meridian/commit/141eab58009dbedb9a41ae904d61eec9e960c5d0)), closes
  [#689](https://github.com/rynfar/meridian/issues/689)
- **settings:** isolate tests from the developer's real settings file
  ([#703](https://github.com/rynfar/meridian/issues/703))
  ([2a30a8c](https://github.com/rynfar/meridian/commit/2a30a8c3d6b1eb4b854c85785d2c46d1d73b9bd4))
- surface claude-code postinstall output instead of silencing it
  ([301cc5c](https://github.com/rynfar/meridian/commit/301cc5ca91dec9efd95049a7b830cd950f6f0289))

## [1.57.0](https://github.com/rynfar/meridian/compare/meridian-v1.56.1...meridian-v1.57.0) (2026-07-24)

### Features

- add Claude Opus 5 to the model list, make it the canonical opus
  ([f0c885c](https://github.com/rynfar/meridian/commit/f0c885c53ec027eafb8f70bf5d68889971f464c7))
- add Claude Opus 5 to the model list, make it the canonical opus
  ([87cfcda](https://github.com/rynfar/meridian/commit/87cfcdadf24c0e64ef08e2ee81fc5d8debc2bfea))
- image input and incomplete status for Responses API (/v1/responses)
  ([37fb773](https://github.com/rynfar/meridian/commit/37fb773744196d72d0c153f0cf693461572617ce))
- support image input and incomplete status in Responses API
  ([92745e0](https://github.com/rynfar/meridian/commit/92745e0cee278bfc70f5bc698e2aa5d50fdae85d))

## [1.56.1](https://github.com/rynfar/meridian/compare/meridian-v1.56.0...meridian-v1.56.1) (2026-07-23)

### Bug Fixes

- **ui:** restore the visual pace bar on account cards ([#681](https://github.com/rynfar/meridian/issues/681))
  ([e7117de](https://github.com/rynfar/meridian/commit/e7117de55263d156f8c4f36c1ca182fb0b552ab4))

## [1.55.1](https://github.com/rynfar/meridian/compare/meridian-v1.55.0...meridian-v1.55.1) (2026-07-23)

### Bug Fixes

- never rename a subagent_type that is already a registered agent
  ([#672](https://github.com/rynfar/meridian/issues/672))
  ([c72f91f](https://github.com/rynfar/meridian/commit/c72f91f723c50b0bd7a90e1351f72558f3b3a6a2)), closes
  [#671](https://github.com/rynfar/meridian/issues/671)

## [1.55.0](https://github.com/rynfar/meridian/compare/meridian-v1.54.0...meridian-v1.55.0) (2026-07-21)

### Features

- **codex:** resume SDK sessions across turns via prompt_cache_key
  ([#655](https://github.com/rynfar/meridian/issues/655)) ([#665](https://github.com/rynfar/meridian/issues/665))
  ([84cbdc5](https://github.com/rynfar/meridian/commit/84cbdc5e06bbff2bf588b5d0075378590d560337))
- install plugins in Docker via MERIDIAN_PLUGINS
  ([dd6e8d3](https://github.com/rynfar/meridian/commit/dd6e8d39753abf9abddae7f48d5f306bf0829cff))
- install plugins in Docker via MERIDIAN_PLUGINS ([#668](https://github.com/rynfar/meridian/issues/668) + fix-ups)
  ([9dcb3d3](https://github.com/rynfar/meridian/commit/9dcb3d337114f9dd803e994cdb4827fd74fe5e0c))

### Bug Fixes

- **docker:** anchor the plugin install root, harden failure paths
  ([9ce7dd9](https://github.com/rynfar/meridian/commit/9ce7dd9ba56d67e458f1e6d1af97d9e1d7af7717))
- explicit session keys override the fork/subagent independence guard
  ([#669](https://github.com/rynfar/meridian/issues/669))
  ([b46e08e](https://github.com/rynfar/meridian/commit/b46e08ed5358c6738e73362fd483524b6b1ef7b7))

## [1.54.0](https://github.com/rynfar/meridian/compare/meridian-v1.53.0...meridian-v1.54.0) (2026-07-19)

### Features

- Claude Design MCP proxy (/v1/design/\*) with dedicated OAuth flow
  ([e1547c3](https://github.com/rynfar/meridian/commit/e1547c3625b486bfcd1864c848babc3098719f28))
- Claude Design MCP proxy (/v1/design/\*) with dedicated OAuth flow
  ([#543](https://github.com/rynfar/meridian/issues/543))
  ([1963c94](https://github.com/rynfar/meridian/commit/1963c94669eaa7821d7f449b195b638c653dfd67))

### Bug Fixes

- **mcp:** stop shell-interpolating grep tool input, treat exit 1 as no matches
  ([05513c4](https://github.com/rynfar/meridian/commit/05513c451725ce75865dfeae4f1dc1b756e17119))

## [1.52.0](https://github.com/rynfar/meridian/compare/meridian-v1.51.0...meridian-v1.52.0) (2026-07-17)

### Features

- add Sonnet 5 to the model list, make it the canonical sonnet ([#631](https://github.com/rynfar/meridian/issues/631))
  ([#644](https://github.com/rynfar/meridian/issues/644))
  ([b1cde57](https://github.com/rynfar/meridian/commit/b1cde574e78b39de7118f356d302da974c99e7ae))
- **cli:** read MERIDIAN_PLUGIN_DIR and MERIDIAN_PLUGIN_CONFIG env vars
  ([59743bd](https://github.com/rynfar/meridian/commit/59743bdf586ede60e08642df1e505f2bf157fcbf))
- env-configurable plugin loading + home-manager plugin settings ([#623](https://github.com/rynfar/meridian/issues/623)
  by [@connor-grady](https://github.com/connor-grady))
  ([b40bfba](https://github.com/rynfar/meridian/commit/b40bfba577b8a5a777f30e1b5f33cde554e05e1b))
- **nix:** add pluginConfig and pluginDir home-manager settings
  ([5cb1821](https://github.com/rynfar/meridian/commit/5cb18211634acd32d1efef38c24d1813791966e1))

### Bug Fixes

- decouple SDK settings from settingSources so memory:false works with claudeMd off
  ([#634](https://github.com/rynfar/meridian/issues/634)) ([#645](https://github.com/rynfar/meridian/issues/645))
  ([379bd6b](https://github.com/rynfar/meridian/commit/379bd6bfa62f96ce1a6f02416aa15f6de421fbd8))
- frame fresh-session replays in a context-only envelope ([#619](https://github.com/rynfar/meridian/issues/619))
  ([#646](https://github.com/rynfar/meridian/issues/646))
  ([ce1f954](https://github.com/rynfar/meridian/commit/ce1f9543a94222c08fbfc548c2889f737ebf6b94))
- hold non-stream denies until turn end — parallel calls survive both modes
  ([#592](https://github.com/rynfar/meridian/issues/592)) ([#647](https://github.com/rynfar/meridian/issues/647))
  ([0d50467](https://github.com/rynfar/meridian/commit/0d50467e4c05e9b127b0f6ba8883f3d01625b2b9))
- **nix:** only export MERIDIAN_PLUGIN_CONFIG when plugins are configured
  ([f241032](https://github.com/rynfar/meridian/commit/f241032fa25929b899ac4d1819302bbd5c297062))
- retry busy-session resume refusals instead of failing deterministically
  ([#630](https://github.com/rynfar/meridian/issues/630)) ([#643](https://github.com/rynfar/meridian/issues/643))
  ([81b589c](https://github.com/rynfar/meridian/commit/81b589c654d7f640e308a079ab45aececf7ae884))

## [1.50.0](https://github.com/rynfar/meridian/compare/meridian-v1.49.1...meridian-v1.50.0) (2026-07-16)

### Features

- **telemetry:** envelope-integrity tripwires for wire-contract violations
  ([#632](https://github.com/rynfar/meridian/issues/632))
  ([4f8db58](https://github.com/rynfar/meridian/commit/4f8db589e1be65e0c83476e6c9926bebbf84c135))

### Bug Fixes

- **passthrough:** hold denies until generation completes ([#552](https://github.com/rynfar/meridian/issues/552)
  streaming red reads) ([#625](https://github.com/rynfar/meridian/issues/625))
  ([df48e3b](https://github.com/rynfar/meridian/commit/df48e3b9f0a374ee4e30665ee10add17da77e98e))
- **passthrough:** suppress the SDK subprocess's scratchpad advertisement
  ([#627](https://github.com/rynfar/meridian/issues/627)) ([#628](https://github.com/rynfar/meridian/issues/628))
  ([18d6b24](https://github.com/rynfar/meridian/commit/18d6b24da8c12a649df852027427d679fcc89fcb))

## [1.49.1](https://github.com/rynfar/meridian/compare/meridian-v1.49.0...meridian-v1.49.1) (2026-07-14)

### Bug Fixes

- **passthrough:** capture parallel same-tool calls instead of dropping them
  ([#620](https://github.com/rynfar/meridian/issues/620))
  ([f732658](https://github.com/rynfar/meridian/commit/f7326582a3ecf5c79ca9cdcc509bd39c3d88b406))
- **passthrough:** strip hook-dropped tool calls from the client response
  ([#622](https://github.com/rynfar/meridian/issues/622))
  ([141bee0](https://github.com/rynfar/meridian/commit/141bee01270d07e09667aea0c3b7a0770b849aff))

## [1.49.0](https://github.com/rynfar/meridian/compare/meridian-v1.48.1...meridian-v1.49.0) (2026-07-13)

### Features

- **adapters:** named adapter instances with per-instance config ([#616](https://github.com/rynfar/meridian/issues/616))
  ([fcc1d3e](https://github.com/rynfar/meridian/commit/fcc1d3ebb54d12f64c880956e4e3ee1692cc730e)), closes
  [#476](https://github.com/rynfar/meridian/issues/476)
- **profiles:** sticky session-to-profile routing via rendezvous hashing
  ([#615](https://github.com/rynfar/meridian/issues/615))
  ([873a53b](https://github.com/rynfar/meridian/commit/873a53b5d96cff5db9ed7bded3971fc71417ba57)), closes
  [#383](https://github.com/rynfar/meridian/issues/383)

### Bug Fixes

- **nix:** patch vendored ELF binaries so claude.exe runs on NixOS
  ([#612](https://github.com/rynfar/meridian/issues/612))
  ([ef899f4](https://github.com/rynfar/meridian/commit/ef899f44461f50166e81b2b4bb73c9d17949c931))
- **replay:** stop rendering Human:/Assistant: transcript lines in prompts
  ([#618](https://github.com/rynfar/meridian/issues/618))
  ([1e1228c](https://github.com/rynfar/meridian/commit/1e1228c46f55129a89b1fc3a32a152ae12d143e9))

## [1.46.0](https://github.com/rynfar/meridian/compare/meridian-v1.45.4...meridian-v1.46.0) (2026-07-13)

### Features

- **models:** route Claude Mythos 5 (claude-mythos-\*) through the fable tier
  ([a42a5cf](https://github.com/rynfar/meridian/commit/a42a5cfcc672e01bbb4e28d7f6042ce4d3f4e156))
- **models:** route Claude Mythos 5 (claude-mythos-\*) through the fable tier
  ([c218527](https://github.com/rynfar/meridian/commit/c218527e4a91e4b65a3cfc12e813f1f51ffcd205))

### Bug Fixes

- give deferred passthrough sessions a turn for ToolSearch discovery
  ([#598](https://github.com/rynfar/meridian/issues/598))
  ([b1e4681](https://github.com/rynfar/meridian/commit/b1e4681adbab4c93e875bb655fba7991a7881c9a))

## [1.45.3](https://github.com/rynfar/meridian/compare/meridian-v1.45.2...meridian-v1.45.3) (2026-07-10)

### Bug Fixes

- apply opencode transforms to the openai adapter ([#587](https://github.com/rynfar/meridian/issues/587))
  ([465cd2d](https://github.com/rynfar/meridian/commit/465cd2d32e285581e0823e68b8793683a1013950))
- clamp token-refresh timer delay to the 32-bit max (Node 26 overflow loop)
  ([#583](https://github.com/rynfar/meridian/issues/583))
  ([7ea7c6f](https://github.com/rynfar/meridian/commit/7ea7c6feacda44bc6029033807100e2e9394a47c))
- populate capabilities on /v1/models so clients allow image input
  ([#585](https://github.com/rynfar/meridian/issues/585))
  ([31b6042](https://github.com/rynfar/meridian/commit/31b604271666d9a8f39dc211563c1919f1519c6b))
- require a meaningful baseline before flagging a context spike ([#586](https://github.com/rynfar/meridian/issues/586))
  ([b469aeb](https://github.com/rynfar/meridian/commit/b469aeb88f5758918ad3c581d81de961690dc7df))
- stop bash redirect heuristic emitting non-path false positives ([#581](https://github.com/rynfar/meridian/issues/581))
  ([b3706b6](https://github.com/rynfar/meridian/commit/b3706b6cb921c73132b420a2b2a2a801e8995d40))
- strip SDK-only context_management from forwarded stream events ([#584](https://github.com/rynfar/meridian/issues/584))
  ([76086ca](https://github.com/rynfar/meridian/commit/76086ca4d94b7df26605d5eebad08e9050e42e84))

## [1.45.2](https://github.com/rynfar/meridian/compare/meridian-v1.45.1...meridian-v1.45.2) (2026-07-10)

### Bug Fixes

- forward token usage on OpenAI-format streaming responses
  ([6c9f04a](https://github.com/rynfar/meridian/commit/6c9f04acbe221a554bb32e8e64ebe3eeb3831f58))
- **passthrough:** truthful deny reasons for dropped tool calls ([#580](https://github.com/rynfar/meridian/issues/580))
  ([661276d](https://github.com/rynfar/meridian/commit/661276d75d8181f5a7da9e2588c28c8058b011db)), closes
  [#552](https://github.com/rynfar/meridian/issues/552)

## [1.44.1](https://github.com/rynfar/meridian/compare/meridian-v1.44.0...meridian-v1.44.1) (2026-06-25)

### Bug Fixes

- implement passthrough for the pi adapter ([#544](https://github.com/rynfar/meridian/issues/544))
  ([dc1bf2f](https://github.com/rynfar/meridian/commit/dc1bf2f2384c39fef98d63b051119b457149032f))

## [1.44.0](https://github.com/rynfar/meridian/compare/meridian-v1.43.0...meridian-v1.44.0) (2026-06-16)

### Features

- **effort:** accept reasoning_effort end-to-end (OpenAI translation + validation)
  ([#536](https://github.com/rynfar/meridian/issues/536))
  ([bf38f2b](https://github.com/rynfar/meridian/commit/bf38f2bfdf6e2005b0367b337272151b8f531110))
- **profiles:** add headless OAuth code flow ([#504](https://github.com/rynfar/meridian/issues/504))
  ([28f6a01](https://github.com/rynfar/meridian/commit/28f6a01c153de03cf7c3737a26daf9ab38f1cb65))

### Bug Fixes

- **docker:** match meridian-v\* release tags for image builds ([#507](https://github.com/rynfar/meridian/issues/507))
  ([186b268](https://github.com/rynfar/meridian/commit/186b2684a66711389af1fd6bdab92969f0ed1b29))
- **logging:** gate [PROXY] operational stderr behind config.silent
  ([#537](https://github.com/rynfar/meridian/issues/537))
  ([e69a8db](https://github.com/rynfar/meridian/commit/e69a8db71c04c8e3b0ab8249835619df413d5d85))
- **openai:** don't inject claude_code preset on /v1/chat/completions
  ([#533](https://github.com/rynfar/meridian/issues/533))
  ([1e8ddd3](https://github.com/rynfar/meridian/commit/1e8ddd3e59ea7e2ac54b837f4ed3e71cabe250e0))
- **profiles:** refresh selected profile credentials ([#500](https://github.com/rynfar/meridian/issues/500))
  ([c389ac1](https://github.com/rynfar/meridian/commit/c389ac1f679e475f8c7e7036bf7f74a6a874d12e))
- **server:** install uncaughtException/unhandledRejection handlers for library consumers
  ([#505](https://github.com/rynfar/meridian/issues/505))
  ([8b77143](https://github.com/rynfar/meridian/commit/8b77143f8f0762d92da2c5a4adec23ee4415c11d))
- **setup:** never overwrite opencode.json; merge non-destructively (closes
  [#519](https://github.com/rynfar/meridian/issues/519)) ([#538](https://github.com/rynfar/meridian/issues/538))
  ([8c5ad3e](https://github.com/rynfar/meridian/commit/8c5ad3e057c08e732cd8078f575455d6d0600cfb))
- **tokenRefresh:** silence scheduled refresh log ([#518](https://github.com/rynfar/meridian/issues/518))
  ([da722a3](https://github.com/rynfar/meridian/commit/da722a397ff5b39e946bf5012b924323fb199c1e))
- Windows build + partial-overlap export dedup ([#510](https://github.com/rynfar/meridian/issues/510))
  ([619a582](https://github.com/rynfar/meridian/commit/619a582db221fd425f16afb0fd5536e58a302a36))

## [1.43.0](https://github.com/rynfar/meridian/compare/meridian-v1.42.1...meridian-v1.43.0) (2026-05-29)

### Features

- support Claude Opus 4.8 ([#521](https://github.com/rynfar/meridian/issues/521))
  ([236781d](https://github.com/rynfar/meridian/commit/236781de81aa1a303e9e766c5c1a69207db3571f))

### Bug Fixes

- **proxy:** support explicit opus 4.6 and 4.7 pins ([#497](https://github.com/rynfar/meridian/issues/497))
  ([597a304](https://github.com/rynfar/meridian/commit/597a3042cbb7435297cab9960c3dccade3e6bd6f))

## [1.42.1](https://github.com/rynfar/meridian/compare/meridian-v1.42.0...meridian-v1.42.1) (2026-05-06)

### Bug Fixes

- **auth-status:** route claude auth status/login through resolver, not PATH
  ([#478](https://github.com/rynfar/meridian/issues/478)) ([#492](https://github.com/rynfar/meridian/issues/492))
  ([5ca8212](https://github.com/rynfar/meridian/commit/5ca82120d3e5114dcc8fce926ee156d9a3380ca0))
- **passthrough:** strip SDK tool catalog and CLAUDE.md from upstream payload
  ([#490](https://github.com/rynfar/meridian/issues/490))
  ([b279fee](https://github.com/rynfar/meridian/commit/b279feed06c8ba035256370c0ccefc712522130d))

## [1.42.0](https://github.com/rynfar/meridian/compare/meridian-v1.41.1...meridian-v1.42.0) (2026-05-06)

### Features

- **diagnostics:** surface resolved Claude executable + source in /health and startup log
  ([#485](https://github.com/rynfar/meridian/issues/485))
  ([c875cb4](https://github.com/rynfar/meridian/commit/c875cb49008641e252f968e8cb4e27a360dd369b))
- register OAuth token as profile (closes [#446](https://github.com/rynfar/meridian/issues/446))
  ([e2c9b81](https://github.com/rynfar/meridian/commit/e2c9b8181d62fcacc9ec740a606af66e719aa781))
- **tokenRefresh:** background scheduler keeps refresh chain warm
  ([becf7f7](https://github.com/rynfar/meridian/commit/becf7f7cebc8fa8dafc631fc4e15e48b2f2af5e9))
- **tokenRefresh:** make scheduler activity visible in default logs
  ([59270c2](https://github.com/rynfar/meridian/commit/59270c21a4c2fcd878a88c2b2a59ecef98d24b89))
- **tokenRefresh:** proactive ensureFreshToken before SDK call
  ([0b82dfc](https://github.com/rynfar/meridian/commit/0b82dfca47e93aef34bff3d24c6ff313bfe69bb4))

### Bug Fixes

- **errors:** broaden isExpiredTokenError to catch generic 401s
  ([91e1bb3](https://github.com/rynfar/meridian/commit/91e1bb3964ea369a514ed0aa9f6ae76b6c9ffd95))
- **plugins:** convert Windows paths to file:// URLs for ESM import
  ([554d70c](https://github.com/rynfar/meridian/commit/554d70cf1ab0359137816a590d7aa5d5608a8812))
- **plugins:** gate pathToFileURL on win32 + add loader to windows-smoke CI
  ([150a456](https://github.com/rynfar/meridian/commit/150a4568a33753af1f1aabe6918bbcf6ceaa16ed))
- **profiles:** clean oauth-token isolation dir on profile remove
  ([39dd273](https://github.com/rynfar/meridian/commit/39dd2730b3ea6a4bbb0a8d486e0e9df4aa176aef))
- **profiles:** isolate oauth-token profile from host ~/.claude
  ([d400c55](https://github.com/rynfar/meridian/commit/d400c5525aaeee7834e0db6bfddfd48b82d6343a))
- **proxy:** fall back to process.cwd() when SDK cwd doesn't exist
  ([#381](https://github.com/rynfar/meridian/issues/381)) ([#473](https://github.com/rynfar/meridian/issues/473))
  ([232f727](https://github.com/rynfar/meridian/commit/232f727d5dfb3d28fc5c7bfeabb4344292fb9878))
- **proxy:** forward auth headers on /v1/chat/completions internal hop
  ([#470](https://github.com/rynfar/meridian/issues/470))
  ([6567639](https://github.com/rynfar/meridian/commit/65676394198cb1fc47b9b30704a872ee1cc57031)), closes
  [#415](https://github.com/rynfar/meridian/issues/415)
- **query:** preserve CLAUDE_CONFIG_DIR for oauth-token profiles under sharedMemory
  ([274dbf1](https://github.com/rynfar/meridian/commit/274dbf18653882e6761ee1fa6676827274c16e3c))
- **security:** require auth on /settings/api/\* and /settings (closes
  [#477](https://github.com/rynfar/meridian/issues/477)) ([#486](https://github.com/rynfar/meridian/issues/486))
  ([5db6341](https://github.com/rynfar/meridian/commit/5db63417ef0e14e63c57f079ce92432f527d9a26))
- **tokenRefresh:** generation-track scheduler to kill orphan chains
  ([aac7c9a](https://github.com/rynfar/meridian/commit/aac7c9a0122410b3fa83487f38a8f4810cb6ab86))

## [1.41.1](https://github.com/rynfar/meridian/compare/meridian-v1.41.0...meridian-v1.41.1) (2026-05-01)

### Bug Fixes

- **droid:** respect MERIDIAN_PASSTHROUGH env (closes [#440](https://github.com/rynfar/meridian/issues/440))
  ([#461](https://github.com/rynfar/meridian/issues/461))
  ([40b1ba8](https://github.com/rynfar/meridian/commit/40b1ba8b4c33854eba8c593325001d402491e5e4))
- **env:** strip CLAUDE_CODE_USE_POWERSHELL_TOOL from SDK env (closes
  [#441](https://github.com/rynfar/meridian/issues/441)) ([#468](https://github.com/rynfar/meridian/issues/468))
  ([c113970](https://github.com/rynfar/meridian/commit/c113970c9a6d4406c3cf87bcff2204a4c6423836))
- **features:** respect codeSystemPrompt=false on passthrough (closes
  [#408](https://github.com/rynfar/meridian/issues/408)) ([#469](https://github.com/rynfar/meridian/issues/469))
  ([2d0130c](https://github.com/rynfar/meridian/commit/2d0130c349ec1598b067c75adc35309bbc16fec5))
- **proxy:** reject empty messages array, defensive array allocation (closes
  [#450](https://github.com/rynfar/meridian/issues/450)) ([#466](https://github.com/rynfar/meridian/issues/466))
  ([611e03c](https://github.com/rynfar/meridian/commit/611e03c4914bb6ae71f8cf7bca9adfd1f041f165))
- **proxy:** use SDK result.usage for non-stream output_tokens (closes
  [#449](https://github.com/rynfar/meridian/issues/449)) ([#465](https://github.com/rynfar/meridian/issues/465))
  ([7a89322](https://github.com/rynfar/meridian/commit/7a893228e0ecf0e83f1aeac1758728e47b898fe8))
- **query:** strip CLAUDE_CONFIG_DIR for sharedMemory instead of setting (closes
  [#453](https://github.com/rynfar/meridian/issues/453)) ([#467](https://github.com/rynfar/meridian/issues/467))
  ([95f61b0](https://github.com/rynfar/meridian/commit/95f61b031456304210853c41480a739ab357349e))
- **resolver:** Windows + broken-postinstall fallbacks (closes [#417](https://github.com/rynfar/meridian/issues/417),
  mitigates [#445](https://github.com/rynfar/meridian/issues/445))
  ([#463](https://github.com/rynfar/meridian/issues/463))
  ([8e088b0](https://github.com/rynfar/meridian/commit/8e088b07ad895898f3115bbf39584fbff286eeeb))
- **tokenRefresh:** write compact JSON for credentials (closes [#452](https://github.com/rynfar/meridian/issues/452))
  ([#464](https://github.com/rynfar/meridian/issues/464))
  ([22c9c41](https://github.com/rynfar/meridian/commit/22c9c41a3cde4f286f8a69f60d9099a5ae9ec65f))
