# High-Performance Concurrent Systems - Low Level Design

## Overview
This repository contains multiple **Low Level Design (LLD)** implementations in Python, optimized for **multi-threaded** and **scalable** environments.  
It demonstrates concurrency handling, ordering guarantees, caching strategies, and rate limiting — all built from scratch without frameworks.

Included Components:
1. **Event Bus** – Ordered event processing with push & poll mechanisms.
2. **Key-Value Database** – Supports TTL, inverse indexing, and search by value.
3. **Rate Limiter** – Token Bucket strategy with per-user limits.
4. **Caching** – LRU and LFU caches with O(1) operations.

---

## 1. Event Bus
A fully functional event distribution system supporting **multiple producers and consumers** while maintaining **order guarantees**.

### Features
- **Multiple consumers per topic** – Each topic supports many subscribers.
- **Ordering with consistent hashing**:
  - Publishing: `hash(topic) % thread_pool_count`
  - Polling: `hash(topic + subscriber) % thread_pool_count`
- **Supports both Push & Poll** delivery mechanisms.
- **Tracks last poll timestamp** for each subscriber.
- **Thread pool execution** for concurrency while preserving order.
- **Retry strategies** for failed deliveries.

### Use Cases
- Real-time messaging systems
- Event streaming platforms
- Log processing pipelines

---

## 2. Key-Value Database
A custom-built key-value store supporting advanced features and **thread-safe operations**.

### Features
- **Keys & values** can be any data type.
- **TTL (Time-To-Live)** support for automatic expiration.
- **Search by value** using inverse indexing to retrieve all keys for a value.
- **Thread-safe** in multi-threaded environments.
- **Scalable** architecture.

### Example
```python
db.put("user:1", {"name": "Alice"}, ttl=60)
db.get("user:1")
db.search_by_value({"name": "Alice"})
```
##3 Rate Limiter
A Token Bucket–based rate limiter to control the number of requests per user within a given time frame.

#Features
- Configurable limits – Define maximum requests per second per user.

- Token Bucket strategy – Smooths out bursts while respecting limits.

- Thread-safe for multi-threaded environments.

- Retry strategies – Allow delayed processing of requests exceeding limits.

- Integrates with Event Bus & Key-Value DB for controlled throughput.
### Example
```python
rate_limiter = RateLimiter(max_requests=5, refill_rate=1)  # 5 requests per second
if rate_limiter.allow_request(user_id="123"):
    process_request()
else:
    retry_later()
```
## 4. Cache (LRU & LFU)
Two caching strategies designed for O(1) get and put operations using a combination of Linked List and Dictionary.
### Features
- LRU (Least Recently Used) – Removes the oldest unused items.

- LFU (Least Frequently Used) – Removes the least accessed items.

- Thread-safe in multi-threaded environments.

- Minimal time complexity – Constant-time access and updates.

- Integrates with Key-Value DB to reduce read latency.

### Example
```python
cache = LRUCache(capacity=100)
cache.put("a", 1)       # Store a value
value = cache.get("a")  # Retrieve the value

lfu_cache = LFUCache(capacity=100)
lfu_cache.put("b", 2)
value = lfu_cache.get("b")
```
##Concurrency & Scalability
- Thread pools for efficient task execution.

- Consistent hashing for order maintenance.

- Locks and synchronization for thread safety.

- Retry strategies implemented in all modules.