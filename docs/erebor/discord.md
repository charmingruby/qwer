# Discord

Configure a bot with slash commands or mentions and run it with the application context.

| Capability | Public API | When to use |
| --- | --- | --- |
| Create a bot | `discord.New` | Set up a Discord bot with its token and application options. |
| Register slash commands | `discord.WithCommands`, `api.Command` | Connect application handlers to slash commands. |
| Register a mention handler | `discord.WithMentionHandler`, `api.MentionHandler` | Respond to bot mentions when the application supports that interaction. |
| Scope command registration | `discord.WithCommandGuild` | Register commands in a specific Discord guild, such as a development guild. |
| Configure the error reply | `discord.WithErrorMessage` | Set the user-facing message for handler failures. |
| Configure outbound HTTP timeout | `discord.WithHTTPTimeout` | Bound Discord API requests. |
| Configure handler timeout | `discord.WithHandlerTimeout` | Bound command or mention processing. |
| Configure reply timeout | `discord.WithReplyTimeout` | Bound the time spent sending replies. |
| Listen for interactions | `Bot.Listen` | Run the bot until the application's context is cancelled or the bot exits. |
