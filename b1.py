# Thông tin sản pham ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lay mã sản phẩm
product_code = product_info[0]

# Lay tên sản phẩm
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
product_length = len(product_info)

# Cập nhật giá bán
product_info = list(product_info)
product_info[3] = 279000
product_info = tuple(product_info)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("So luong thong tin sản pham:", product_length)
print("Thong tin sản pham sau cap nhat:", product_info)