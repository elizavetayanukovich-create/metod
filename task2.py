def group_repeats(lst):
    if not lst:
        return

    current_group = [lst[0]]

    for i in range(1, len(lst)):
        if lst[i] == lst[i - 1]:
            current_group.append(lst[i])
        else:
            yield current_group
            current_group = [lst[i]]
    yield current_group


data = [1, 1, 1, 2, 2, 3, 3, 4, 4, 5, 4, 5, 4, 4, 7]

for group in group_repeats(data):
    print(group)
