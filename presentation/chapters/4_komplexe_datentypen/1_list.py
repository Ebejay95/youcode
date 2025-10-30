nums = [3, 1, 2, 2]
print(nums)
print(nums[0])
nums.append(5)            # [3,1,2,2,5]
print(nums)
nums.remove(1)            # [3,2,2,5]
print(nums)
x = nums.pop()            # x=5, nums=[3,2,2]
print(nums)
print(x)
nums.sort()               # [2,2,3]
print(nums)

# Kopie vs. Referenz:
a = nums[:]               # flache Kopie (neue Liste, gleiche Elemente)
b = nums                  # Referenz (selbe Liste)

# Zeige Unterschied Kopie vs. Referenz:
b[0] = 999
print("nums nach b[0]=999:", nums)  # nums geändert, weil b dieselbe Liste ist
print("a (flache Kopie) bleibt:", a)

# Flache vs. tiefe Kopie bei verschachtelten Listen:
# mache nums verschachtelt
nums.append([7, 8])       # nums = [999, 2, 3, [7, 8]]
print("nums mit verschachteltem Element:", nums)

shallow = nums[:]         # flache Kopie
from copy import deepcopy
deep = deepcopy(nums)     # tiefe Kopie

# ändere das innere, verschachtelte Element
nums[-1][0] = 42          # inneres Listenelement mutiert

print("nums nach innerer Änderung:       ", nums)     # [999, 2, 3, [42, 8]]
print("shallow (flache Kopie) spiegelt's:", shallow)  # zeigt auch [42, 8]
print("deep (tiefe Kopie) bleibt:        ", deep)     # bleibt bei [7, 8]
