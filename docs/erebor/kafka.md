# Kafka

Import `github.com/charmingruby/erebor/messaging/kafkax` to consume records as part of a consumer group or publish records to a topic. The package is introduced in [Erebor PR #5](https://github.com/charmingruby/erebor/pull/5).

| Capability | Public API | When to use |
| --- | --- | --- |
| Configure a consumer group | `kafkax.NewListener(brokers, topics, groupID)` | Subscribe to topics under a stable group ID. Partitions without a committed offset start at the earliest available record. |
| Consume and commit records | `Listener.Listen(ctx, handle)` | Process records sequentially and commit each offset synchronously after the handler succeeds. |
| Close a listener | `Listener.Close()` | Release the reader and leave the consumer group after `Listen` returns. |
| Configure a publisher | `kafkax.NewPublisher(brokers)` | Publish synchronously to topics on the configured brokers. |
| Publish one record | `Publisher.Publish(ctx, topic, key, value)` | Send a record and wait for acknowledgment from all in-sync replicas. |
| Close a publisher | `Publisher.Close()` | Wait for pending writes and release publisher resources. |

Persist the handler's result before returning success and tolerate redelivery after an unconfirmed offset commit. Use `Record.Topic`, `Record.Partition`, and `Record.Offset` to identify a record. `Record.HighWaterMark` exposes the broker's partition high watermark.

Each listener accepts one call to `Listen`. Cancel its context to stop consumption. After it returns, close the listener and construct a new one with the same group ID to resume from the group's committed offsets.

The publisher hashes non-nil keys to select a partition and uses a batch size of one, so each record can be sent without waiting for a batch to fill. If the context is canceled while publishing, Kafka may still receive the record. Retrying that publish can produce a duplicate.
