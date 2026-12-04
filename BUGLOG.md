# BUGLOG

## Bug 1 
- Symptom: A line with an empty middle field was accepted.
- Cause: Only the first field was checked.
- Fix: Check all fields using any().

## Bug 2
- Symptom: A one-digit hour such as 7:14:22 was parsed incorrectly.
- Cause: The function always sliced the first two characters.
- Fix: Split the time using ':' and convert the first part to int.

## Bug 3 
- Symptom: Counts from previous calls leaked into later calls.
- Cause: Mutable default dictionary.
- Fix: Use None and create a fresh dictionary inside the function.

## Bug 4 
- Symptom: The larger hour won when counts were equal.
- Cause: Using >= instead of >.
- Fix: Use > so the earlier hour remains selected.
