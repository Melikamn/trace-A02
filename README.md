
## Git Conflict
A real add/add conflict was created by adding conflict.txt independently
on feature/conflict and feature/report. Both branches contained different
content. I resolved it manually by preserving both versions.

## Algorithm Trace — top_k

Input: ['moon', 'sun', 'moon', 'moon', 'moon', 'star']
k = 2

| Step | Item | moon | sun | star |
|---|---|---:|---:|---:|
| 1 | moon | 1 | 0 | 0 |
| 2 | sun | 1 | 1 | 0 |
| 3 | moon | 2 | 1 | 0 |
| 4 | moon | 3 | 1 | 0 |
| 5 | moon | 4 | 1 | 0 |
| 6 | star | 4 | 1 | 1 |
| 7 | First selection | 4 | 1 | 1 |
| 8 | Second selection | used | 1 | 1 |

Result: ['moon', 'sun']
