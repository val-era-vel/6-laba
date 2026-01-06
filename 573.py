list1 = input().split()
list2 = input().split()
set1 = set()
for x in list1:
    set1.add(int(x))
set2 = set()
for x in list2:
    set2.add(int(x))
common = []
for x in set1:
    if x in set2:
        common.append(x)
common.sort()
print(*(common))