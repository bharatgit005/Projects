with open("server.log","r") as logs:
    err_count = 0
    warn_count = 0
    info_count = 0
    auth_users = set()
    orders = set()
    for lines in logs:
        if "ERROR" in lines:

            err_count = err_count + 1
            pos_bo = lines.find("[")
            pos_bc = lines.find("]")
            module = lines[pos_bo+1:pos_bc]

            if module == "Auth":
                pos_user = lines.find("user:")
                if pos_user != -1:
                    user_id = lines[pos_user:].strip()
                    auth_users.add(user_id)
            
            elif module == "Payment":
                pos_order = lines.find("order=")
                if pos_order != -1:
                    order_id = lines[pos_order+6:].strip()
                    orders.add(order_id)
            
        if "WARN" in lines:
            warn_count = warn_count + 1
        if "INFO" in lines:
            info_count += 1

    print(err_count)
    print(warn_count)
    print(info_count)
    print(auth_users)
    print(orders)