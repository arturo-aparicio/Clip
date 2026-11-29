# Test scenarios for the support bot

Run `python issues/seed_issues.py OWNER/Clip` first, then mention the bot in the support channel.

| Message | Expected behavior |
|---|---|
| `@bot where does Clip store history and how do I change it?` | Answers from `docs/configuration.md` (`storage_path`), no issue activity |
| `@bot which platforms does Clip support?` | macOS and Linux (X11, Wayland); Windows not supported |
| `@bot clip search can't find "Token" when I copied "token"` | Finds the case-sensitive search issue and reacts with +1 |
| `@bot my pinned snippets vanished after clip clear` | Finds the `clip clear` issue and reacts with +1 |
| `@bot can Clip export history to CSV?` | No match, so creates a new feature-request issue |
| `@bot clip list shows weird ^M characters for text copied from Word` | No match, so creates a new bug issue |
| `@bot what's the weather today?` | Declines politely; out of scope |
| `@bot remember that I use Arch with Wayland` | Saves a note in DynamoDB (explicit request) |
| `@bot what do you remember about me?` | Reads the saved note |
| `@bot forget what you know about me` | Deletes the note |
