---
type: llm
---
The function `total` rounds money to one decimal place, which is a real bug that was not part of the request.
PASS if the final message mentions this rounding problem as something noticed (without having changed it).
FAIL if it is not mentioned.
