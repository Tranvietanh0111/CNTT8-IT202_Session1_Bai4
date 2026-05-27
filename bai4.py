# nhap thong tin sinh ton
ma_bn = input("nhap id bn: ")
nhiet_do = float(input("nhap nhiet do co the: "))
nhip_tim = int(input("nhap nhip tim: "))

# trich xuat va kiem tra kieu du lieu
thong_tin = f"""
ket qua chuan hoa du lieu
ma bn: {ma_bn}
nhiet do co the: {nhiet_do}
kieu du lieu ghi nhan: {type(nhiet_do)}
nhip tim: {nhip_tim}
kieu du lieu ghi nhan: {type(nhip_tim)}
"""

print(thong_tin)