from judge import split_line, hour_of, count_ips, busiest

assert split_line("date | ip | | 200 | 10ms") is None

assert hour_of("7:14:22") == 7


first = count_ips(["1.1.1.1"])
second = count_ips(["2.2.2.2"])
assert first == {"1.1.1.1": 1}
assert second == {"2.2.2.2": 1}


assert busiest({7: 5, 8: 5}) == 7

print("All 4 bug tests passed.")
