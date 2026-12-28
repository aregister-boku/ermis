# iPhone storage check before classmate invitations

**Open.** January 4, 2027 is the owner-confirmed school restart. Begin the device test this week. Do not shorten the interval to meet the calendar or treat successful desktop WebKit tests as phone results. Use the current independent staging version and record both versions if it changes during the test.

[WebKit tracking prevention](https://webkit.org/tracking-prevention/) describes a seven-day limit on script-writable storage without interaction and an exemption for the first-party domain of Home Screen web apps. [WebKit’s installation notes](https://webkit.org/blog/14787/webkit-features-in-safari-17-2/) distinguish cookies from local storage. [Apple’s iPhone instructions](https://support.apple.com/guide/iphone/open-as-web-app-iphea86e5236/27/ios/27) cover installation. Storage can still be cleared. The manifest supplies launch information and icons. It provides neither sync nor offline practice.

## Rehearse on a current physical iPhone

Use a disposable Safari profile, normal browsing, tracking prevention at its usual setting, and synthetic answers only. Never clear production or import a real backup into staging. Use the independent staging URL after deployment. Record model, iOS build, Safari settings, free space, date, URL and app version. Stop if existing work appears.

1. In Safari, answer five items, use one hint and leave a draft. Record answer count, streak, section progress and any earned badges. Download JSON to Files before installing. In Files, verify the name follows `ermis-backup-YYYY-MM-DD.json` and the file is nonempty. Keep a second synthetic copy named `athena-backup-YYYY-MM-DD.json` to check older filenames.
2. Use Share → Add to Home Screen. Enable Open as Web App where offered. Launch via the icon. Confirm staging identity, icon, launch path and standalone behavior. Record whether any history carried over before restoring. Restore the synthetic file twice, once with each filename, and compare counts, badges, lesson notes if present, and draft. A second restore must add no duplicates.
3. Answer one more item from the icon. Export that copy separately. Reopen Safari to check isolation and restore the newer file there. Verify both directions and keep both files. Confirm Help and milestone downloads work with VoiceOver and larger text.
4. Record last interactions. Leave Safari’s Ermis site untouched through at least eight separate days of actual Safari use. Use unrelated sites on those days. Avoid other pages under the same site and record any accidental visits. Leave the installed copy unused too. Do not change the clock. For a boundary comparison use a separate test device or repeat a fresh interval. Opening the same test midway may reset the observation.
5. On return, record both profiles before any restore. Compare answer IDs and counts, drafts and earned awards. If storage is missing, verify the backup restores it. Record other possible causes such as low space or clearing site data. One successful return does not establish durability. Do not attribute loss to tracking prevention from timing alone.

## Before invitations

The owner requested production v1.26.4 on December 28 with device testing still pending. Before inviting classmates, record actual device results and verify that the email links in Help and recovery open a blank draft to Andrea Register on the phone. No message or attachment is needed. Use only test data. Keep recent backups while the multi-day check runs. Check that the recovery screen explains duplicate records, confirms a verified save and lets the learner continue.

## Private results log

| Observation | Safari | Home Screen |
|---|---|---|
| Device, build, settings and candidate | Pending | Pending |
| Before and immediately after install | Pending | Pending |
| After restore, repeat and round trip | Pending | Pending |
| Last interaction and Safari usage days | Pending | Pending |
| Return before restore and after recovery | Pending | Pending |

Pause invitations for missing or duplicated progress, failed export or restore, unsafe file handling or an unexplained change of origin. Keep participant data and backup files out of GitHub. The production manifest uses the name Ermis and resolves its identity, launch path and scope from the production directory. Check the launch destination on the device. Recheck the review inventory after adding files.
