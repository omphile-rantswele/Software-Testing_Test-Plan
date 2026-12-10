# Week 1 Evidence Reconciliation

**Candidate:** Lehlohonolo Motsoeneng  
**Project:** PathFinder AI  
**Reconciliation date:** 2026-12-10

## Verification summary

| Check | Result |
|---|---|
| PNG files in the candidate evidence tree | 68 |
| PNGs opened successfully | 68 |
| Indexed screenshot paths missing on disk | 0 |
| Screenshot files missing from the index | 0 |
| Filename dimensions inconsistent with image dimensions | 0 |
| Empty or unreadable images | 0 |

All 68 PNGs were opened with the Windows image decoder. Every screenshot path in [Evidence-Index.md](Evidence-Index.md) exists, and every PNG is indexed. The three TC-W2-017 regression screenshots that were previously unindexed are now included. No prior screenshots were deleted or overwritten.

## Evidence notes

- The TC-W1-003 screenshot shows the cleared registration form. The pending-confirmation notice had expired before capture; the candidate's direct observation is recorded in the separate authentication retest.
- The TC-W1-016 screenshot shows the Google provider redirect only. It does not show a completed OAuth callback or signed-in application session.
- TC-W2-007 screenshots show the empty composer. The Lovable editor badge overlaps part of Send in the component capture; the click needed a forced pointer action, and the test record reports this limitation and the observed absence of a message-insert request.
- TC-W2-008 includes focused before/after message captures. The full transcript text and length were also compared programmatically; no new message was sent.
- TC-W2-018 uses a textual CSV/evidence audit report rather than a browser screenshot because it validates records rather than application UI.

Six screenshot filenames were corrected to match their actual pixel dimensions. Additional focused UI captures were named with their actual image dimensions. The image data was not altered.

## Conclusion

The evidence index reconciles with the on-disk PNG set. The evidence supports the recorded outcomes, subject to the case-specific limitations above; it does not remove the open TC-W1-019 defect or prove the untested OAuth callback.

