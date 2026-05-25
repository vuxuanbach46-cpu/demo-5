raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "

product_list = []

while True : 
  print('\n==== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG ====')
  print("""1 .Hiển thị chuỗi mã vạch gốc
2. Giải mã, làm sạch và in báo cáo kiểm kê
3. Tra cứu nhanh theo đuôi Serial
4. Thoát chương trình""")
  
  choice = int(input('\nNhập lựa chọn của bạn(1-4): '))
  match choice :
    case 1 :
      print(f"\nDữ liệu gốc: {raw_batch}")
    case 2 :
      count = 0 
      product = raw_batch.split(";")
      for i in product :
        i = i.strip().upper()
        
        parts = i.split("-")
        
        product_name = parts[0].strip()
        product_country = parts[1].strip()
        year ="20" + parts[2].strip()
        product_id = parts[3].strip()
        if product_id.isdigit() : 
          status = 'Pass'
          count += 1
        else : 
          status = 'Loi Serial - Reject'
        
        product_info = {
          "product_name" : product_name ,
          "product_country" : product_country ,
          "year" : year ,
          "product_id" : product_id ,
          "status" : status
        }
        
        product_list.append(product_info)
      print("\n{:<15} {:<15} {:<15} {:<15} {:<25}".format("MÃ SP","XUẤT XỨ","NĂM SX","SERIAL","TRẠNG THÁI" ))
      print('-' * 80)
      for j in product_list :
        print("{:<15} {:<15} {:<15} {:<15} {:<25}".format(j["product_name"] , j["product_country"] , j["year"] , j["product_id"] , j["status"]))
    case 3 :
      if len(product_list) == 0 :
        print("Hãy chọn chức năng 2 để chuẩn hóa dữ liệu trước !!")
        continue
      
      found = False
      search = input("Nhập 2 số cuối serial cần tim: ").strip()
      
      for k in product_list :
        
        serial = k["product_id"]
        
        if search == serial[-2:] :
          print("========== SẢN PHẨM CẦN TÌM ==========")
          print("\n{:<15} {:<15} {:<15} {:<15} {:<25}".format("MÃ SP","XUẤT XỨ","NĂM SX","SERIAL","TRẠNG THÁI" ))
          print('-' * 80)
          print("{:<15} {:<15} {:<15} {:<15} {:<25}".format(k["product_name"] , k["product_country"] , k["year"] , k["product_id"] , k["status"]))
          
          found = True
          break
        
      if found == False :
        print('Không tìm thấy sản phẩm')
      
    case 4 :
      print('\nThoát chương trình')
      break
    case _ :
      print('\nLựa chọn khoong hợp lệ')
      continue
    