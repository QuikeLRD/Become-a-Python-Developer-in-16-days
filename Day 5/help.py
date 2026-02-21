phone_brands = {"Samsung", "Xiaomi", "Apple", "Huawei", "LG"}
tv_brands = {"Sony", "Philips", "Samsung", "LG"}

isolate_sets = tv_brands.isdisjoint(phone_brands)

print(isolate_sets)