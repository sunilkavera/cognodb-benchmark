# Graph Database Cloud Benchmarking

Benchmarking CognoDB Cloud against other managed graph database platforms.

## Objective

Compare graph database performance using the same dataset and equivalent test conditions.

## Databases

- CognoDB Cloud
- Database 2
- Database 3
- Database 4
- Database 5

## Benchmark Metrics

- Data loading performance
- 1-hop traversal
- 2-hop traversal
- 3-hop traversal
- Point lookup
- Indexed/filtered lookup
- Aggregation
- Read/write workload
- p50 and p95 latency
- Resource usage

## Status

Initial project setup completed.

## Benchmark Results

The CognDB benchmark was executed on the loaded graph dataset.

### Dataset Statistics

- Nodes: 14,557
- Relationships: 20,000

### Query Performance

| Query | Records Returned | Execution Time |
|---|---:|---:|
| Count Users | 1 | 17339.09 ms |
| Count Relationships | 1 | 318.82 ms |
| Find Connections | 100 | 320.74 ms |

### Conclusion

The benchmark successfully measured graph query execution times in CognDB.
The relationship-count and connection queries completed much faster
than the user-count query in this benchmark run.