<p align="center"><strong>English</strong> · <a href="BAD_CASES.zh-CN.md">简体中文</a></p>

# Task selection and review

| Failure mode | How to check |
| --- | --- |
| Repeated impacts from one source count as multiple objects | Use frames showing the container being opened, the objects spread out or the final resting state. Define exactly what to count and when. |
| Commentary gives away the answer | Compare the input interval with the evidence timestamps. Exclude speech that states the answer directly. |
| A visual mask leaves later frames or a full audio track in the video | Trim the video file at the cutoff, remove its audio track and provide the recording separately. |
| The source cannot support a precise value | Require an explicit experimental record, a clear reading or an event that can be checked frame by frame. Identify estimates as estimates. |
| Tasks from one source appear in different splits | Group tasks by source ID. Check `metadata.json` for overlapping audio. |
| Left and right are inferred from volume alone | Verify channel independence. Exclude duplicated channels, ambiguous directions and undocumented channel swaps from localization references. |
| A contradictory answer receives partial credit | Require one structured answer. Reject missing items, extra fields, duplicate keys, incorrect types and non-finite numbers. |

Report exploratory results separately. Whenever audio, video or a time window changes, recheck the reference answer, input hashes, evidence frames, visual cutoff and scoring boundaries.
