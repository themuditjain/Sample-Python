def getMinTime(start_time, end_time, max_usage):
    # record +1 at start, -1 at end+1
    events = {}
    for s, e in zip(start_time, end_time):
        events[s] = events.get(s, 0) + 1
        events[e + 1] = events.get(e + 1, 0) - 1

    times = sorted(events.keys())
    users_active = 0
    total_usage = 0    # usage accumulated up to time (prev_time - 1)
    prev_time = None

    for t in times:
        if prev_time is not None:
            duration = t - prev_time  # number of seconds where users_active is constant

            if users_active > 0:
                remaining = max_usage - total_usage
                # If we can reach the target inside this span
                if remaining <= users_active * duration:
                    # seconds needed (ceiling)
                    sec_needed = (remaining + users_active - 1) // users_active
                    # first second where usage >= max_usage is prev_time + sec_needed - 1
                    return prev_time + sec_needed - 1

                # otherwise consume whole span
                total_usage += users_active * duration

        # apply changes at time t (these affect from time t onwards)
        users_active += events[t]
        prev_time = t

    return -1


# --------------------------
# SAMPLE TESTS
# --------------------------

print("Running sample tests...\n")

# Sample Case 0
s1 = [1, 2, 3]
e1 = [4, 5, 6]
max_u1 = 10
print("Sample 0 Expected: 5   Got:", getMinTime(s1, e1, max_u1))

# Example from description
s2 = [1, 2, 3]
e2 = [2, 3, 4]
max_u2 = 3
print("Example Expected: 2   Got:", getMinTime(s2, e2, max_u2))

# Sample Case 1
s3 = [1, 4]
e3 = [3, 4]
max_u3 = 10
print("Sample 1 Expected: -1  Got:", getMinTime(s3, e3, max_u3))

# ------------------------------------
# OPTIONAL: Enter your own test values
# ------------------------------------

def custom_test():
    print("\nCustom Test:")
    n = int(input("Number of users: "))
    st = []
    et = []
    print("Enter start_time values:")
    for _ in range(n):
        st.append(int(input()))

    print("Enter end_time values:")
    for _ in range(n):
        et.append(int(input()))

    mx = int(input("Enter max_usage: "))
    print("Result:", getMinTime(st, et, mx))


# Uncomment to allow manual testing:
# custom_test()