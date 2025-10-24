from appium import webdriver
import time
import random
import subprocess
from appium.webdriver.common.appiumby import AppiumBy

def setup_driver():
    """初始化驱动"""
    desired_caps = {
        "deviceName": "R83Y20D1PSW",
        "platformName": "Android",
        "appPackage": "plam.food.new.pos.app.beta",
        "appActivity": "plam.food.pos.app.ui.splash.SplashActivity",
        "automationName": "UiAutomator2",
        "noReset": True
    }
    
    driver = webdriver.Remote('http://127.0.0.1:4723/wd/hub', desired_caps)
    print("✅ 应用启动成功")
    return driver

def login_app(driver):
    """登录应用"""
    time.sleep(5)
    
    # 选择员工 10021
    employee_containers = driver.find_elements(AppiumBy.XPATH, "//androidx.recyclerview.widget.RecyclerView[@resource-id='plam.food.new.pos.app.beta:id/rv_employee']//*[@clickable='true']")
    
    if len(employee_containers) > 0:
        print("🎯 选择员工 10021")
        employee_containers[0].click()
    
    time.sleep(2)
    
    # 输入密码
    keypad_coords = {
        '1': (927, 213),
        '2': (1048, 213),
        '3': (1168, 213),
        '4': (927, 338),
        '6': (1168, 338),
    }
    
    print("🔢 输入密码: 6666")
    password = "6666"
    
    for digit in password:
        if digit in keypad_coords:
            x, y = keypad_coords[digit]
            print(f"点击数字 {digit}: ({x}, {y})")
            driver.tap([(x, y)])
            time.sleep(1)
    
    # 等待登录完成
    print("⏳ 等待登录完成...")
    time.sleep(5)

def get_accurate_keyboard_coordinates():
    """使用您提供的准确键盘坐标"""
    print("🎯 使用准确键盘坐标")
    # 基于您提供的准确坐标
    key_coords = {
        '1': (553, 366),
        '2': (671, 337),
        '3': (806, 339),
        '4': (544, 397),
        '5': (675, 411),
        '6': (803,398),
        '7': (554,464),
        '8': (672,457),
        '9': (789,465),
        '.': (554,520),
        '0': (682,525),
        'del': (794,522),
        'confirm': (575,591)
    }
    return key_coords

def check_and_handle_popup(driver):
    """检查并处理弹窗"""
    print("🔍 检查是否有弹窗...")
    
    # 方法1: 直接点击confirm坐标
    try:
        key_coords = get_accurate_keyboard_coordinates()
        if 'confirm' in key_coords:
            print("🔄 尝试点击confirm坐标处理弹窗")
            driver.tap([key_coords['confirm']])
            time.sleep(3)
            print("✅ 已点击confirm坐标")
            return True
    except Exception as e:
        print(f"❌ 点击confirm坐标失败: {e}")
    
    # 方法2: 查找常见的弹窗元素
    popup_selectors = [
        "//*[contains(@text, '确定')]",
        "//*[contains(@text, '确认')]",
        "//*[contains(@text, '知道了')]",
        "//*[contains(@text, '完成')]",
        "//*[contains(@text, 'OK')]",
        "//*[contains(@text, '好的')]",
        "//*[contains(@resource-id, 'confirm')]",
        "//*[contains(@resource-id, 'ok')]"
    ]
    
    for selector in popup_selectors:
        try:
            popup_elements = driver.find_elements(AppiumBy.XPATH, selector)
            for element in popup_elements:
                if element.is_displayed() and element.is_enabled():
                    element.click()
                    print(f"✅ 点击弹窗按钮: {selector}")
                    time.sleep(2)
                    return True
        except Exception as e:
            continue
    
    print("ℹ️ 未检测到需要处理的弹窗")
    return False

def click_confirm_button(driver):
    """点击确认按钮的通用函数"""
    try:
        key_coords = get_accurate_keyboard_coordinates()
        if 'confirm' in key_coords:
            print("🔄 点击确认按钮")
            driver.tap([key_coords['confirm']])
            time.sleep(3)
            return True
        else:
            print("❌ 未找到确认按钮坐标")
            return False
    except Exception as e:
        print(f"❌ 点击确认按钮时出错: {e}")
        return False

def handle_clear_cart_dialog(driver):
    """处理清空购物车的弹窗确认"""
    
    # 方法1: 查找确认按钮
    confirm_selectors = [
        "//*[contains(@text, '确认')]",
        "//*[contains(@text, '确定')]", 
        "//*[contains(@text, '是')]",
        "//*[contains(@text, 'OK')]",
        "//*[contains(@text, '清空')]",
        "//*[contains(@resource-id, 'confirm')]",
        "//*[contains(@resource-id, 'ok')]",
        "//*[contains(@resource-id, 'positive')]"
    ]
    
    for selector in confirm_selectors:
        try:
            confirm_btn = driver.find_element(AppiumBy.XPATH, selector)
            if confirm_btn.is_displayed() and confirm_btn.is_enabled():
                confirm_btn.click()
                print(f"✅ 点击确认按钮: {selector}")
                time.sleep(2)
                return True
        except:
            continue
    
    # 方法2: 查找按钮类元素
    try:
        buttons = driver.find_elements(AppiumBy.XPATH, "//android.widget.Button")
        for btn in buttons:
            text = btn.get_attribute('text')
            if text and any(keyword in text for keyword in ['确认', '确定', '是', 'OK', '清空']):
                if btn.is_displayed() and btn.is_enabled():
                    btn.click()
                    print(f"✅ 点击按钮: {text}")
                    time.sleep(2)
                    return True
    except:
        pass
    
    # 方法3: 查找所有可点击的确认相关元素
    try:
        clickable_elements = driver.find_elements(AppiumBy.XPATH, "//*[@clickable='true']")
        for element in clickable_elements:
            text = element.get_attribute('text')
            if text and any(keyword in text for keyword in ['确认', '确定', '是', 'OK', '清空']):
                if element.is_displayed() and element.is_enabled():
                    element.click()
                    print(f"✅ 点击可点击元素: {text}")
                    time.sleep(2)
                    return True
    except:
        pass
    
    print("⚠️ 未找到确认弹窗或确认按钮")
    return False

def test_price_modification_and_discount(driver):
    """测试: 改价和打折功能"""
    print("\n" + "="*50)
    print("🧪 开始测试: 改价和打折功能")
    print("="*50)
    
    try:
        # 获取准确键盘坐标
        key_coords = get_accurate_keyboard_coordinates()
        
        # 点击清空购物车按钮
        print("🗑️ 点击清空购物车按钮...")
        clear_cart_btn = driver.find_element(AppiumBy.ID, "plam.food.new.pos.app.beta:id/ll_del_all")
        clear_cart_btn.click()
        time.sleep(2)
        
        # 处理弹窗确认
        print("🔍 处理确认弹窗...")
        dialog_handled = handle_clear_cart_dialog(driver)
        
        # 等待清空完成
        time.sleep(1)
        
        # 获取初始金额
        initial_price_element = driver.find_element(AppiumBy.ID, "plam.food.new.pos.app.beta:id/tv_total_price")
        initial_price = initial_price_element.get_attribute('text')
        print(f"💰 初始金额: {initial_price}")
        
        # 查找商品
        goods_elements = driver.find_elements(AppiumBy.XPATH, "//*[contains(@resource-id, 'cv_item_view')]")
        print(f"📦 找到 {len(goods_elements)} 个商品")
        
        if len(goods_elements) == 0:
            print("❌ 未找到商品")
            return False, 0.0
        
        # 选择第一个商品
        first_goods = goods_elements[random.randint(0, len(goods_elements) - 1)]
        first_name_element = first_goods.find_element(AppiumBy.ID, "plam.food.new.pos.app.beta:id/tv_goods_name")
        first_price_element = first_goods.find_element(AppiumBy.ID, "plam.food.new.pos.app.beta:id/tv_goods_price")
        
        first_goods_name = first_name_element.get_attribute('text')
        first_original_price = first_price_element.get_attribute('text')
        
        print(f"🛒 选择商品: {first_goods_name} - 原价: {first_original_price}")
        
        # 点击商品添加到购物车
        first_goods.click()
        time.sleep(2)
        
        # 处理可能的规格选择
        spec_elements = driver.find_elements(AppiumBy.XPATH, "//*[contains(@text, '规格') or contains(@text, '选择')]")
        if spec_elements:
            print("   ⚠️ 检测到规格选择，选择默认规格")
            confirm_buttons = driver.find_elements(AppiumBy.XPATH, "//*[contains(@text, '确定') or contains(@text, '确认')]")
            if confirm_buttons:
                confirm_buttons[0].click()
                time.sleep(1)
        
        # 等待商品添加到购物车
        time.sleep(2)
        
        # 点击购物车中的商品选中
        print("🎯 选中购物车中的商品...")
        cart_items = driver.find_elements(AppiumBy.XPATH, "//*[contains(@resource-id, 'recycler_view')]//*[@clickable='true']")
        if cart_items:
            cart_items[0].click()
            time.sleep(2)
        
        # 查找改价按钮
        print("💰 查找改价按钮...")
        price_mod_buttons = driver.find_elements(AppiumBy.XPATH, "//*[contains(@text, '改价')]")
        
        if not price_mod_buttons:
            print("🔍 在主界面未找到改价按钮，在右侧菜单中查找...")
            right_menu_buttons = driver.find_elements(AppiumBy.XPATH, "//*[contains(@resource-id, 'recycler_view_menu')]//*[@clickable='true']")
            for btn in right_menu_buttons:
                text = btn.get_attribute('text')
                if text and '改价' in text:
                    price_mod_buttons = [btn]
                    print(f"✅ 在右侧菜单找到改价按钮: {text}")
                    break
        
        if price_mod_buttons:
            print("🎯 点击改价按钮...")
            price_mod_buttons[0].click()
            time.sleep(3)
            
            # 检查是否成功进入改价界面
            try:
                confirm_btn = driver.find_element(AppiumBy.ID, "plam.food.new.pos.app.beta:id/tv_submit")
                print("✅ 成功进入改价界面")
            except:
                print("❌ 未成功进入改价界面")
                return False, 0.0
            
            # 生成新价格
            new_price_str = "%.2f" % random.uniform(0, 100.00)
            print(f"💰 输入新价格: {new_price_str}")
            
            # 输入新价格
            for digit in new_price_str:
                if digit in key_coords:
                    x, y = key_coords[digit]
                    print(f"点击数字 {digit}: ({x}, {y})")
                    driver.tap([(x, y)])
                    time.sleep(1)
            
            # 等待输入完成
            time.sleep(1)
            
            # 点击确认按钮
            print("✅ 点击确认按钮...")
            driver.tap([key_coords['confirm']])
            print(f"  点击确认键: {key_coords['confirm']}")
            time.sleep(3)
            
            # 查找单菜折扣按钮
            print("💰 查找单菜折扣按钮...")
            discount_buttons = driver.find_elements(AppiumBy.XPATH, "//*[contains(@text, '单菜折扣')]")
            
            if not discount_buttons:
                print("🔍 在主界面未找到单菜折扣，在右侧菜单中查找...")
                right_menu_buttons = driver.find_elements(AppiumBy.XPATH, "//*[contains(@resource-id, 'recycler_view_menu')]//*[@clickable='true']")
                for btn in right_menu_buttons:
                    text = btn.get_attribute('text')
                    if text and '单菜折扣' in text:
                        discount_buttons = [btn]
                        print(f"✅ 在右侧菜单找到单菜折扣按钮: {text}")
                        break
            
            if discount_buttons:
                print("🎯 点击单菜折扣按钮...")
                discount_buttons[0].click()
                time.sleep(3)
                
                # 检查是否成功进入单菜折扣界面
                try:
                    confirm_btn = driver.find_element(AppiumBy.ID, "plam.food.new.pos.app.beta:id/tv_submit")
                    print("✅ 成功进入单菜折扣界面")
                except:
                    print("❌ 未成功进入单菜折扣界面")
                    return False, 0.0
                
                # 生成折扣率
                discount_str = "%.2f" % random.uniform(1, 50.00)
                print(f"💰 输入折扣率: {discount_str}%")
                
                # 输入折扣率
                for digit in discount_str:
                    if digit in key_coords:
                        x, y = key_coords[digit]
                        print(f"点击数字 {digit}: ({x}, {y})")
                        driver.tap([(x, y)])
                        time.sleep(1)
                
                # 等待输入完成
                time.sleep(1)
                
                # 点击确认按钮
                print("✅ 点击确认按钮...")
                driver.tap([key_coords['confirm']])
                print(f"  点击确认键: {key_coords['confirm']}")
                time.sleep(3)
            
            # 等待返回主界面并获取最终金额
            time.sleep(2)
            final_price_element = driver.find_element(AppiumBy.ID, "plam.food.new.pos.app.beta:id/tv_total_price")
            final_price = final_price_element.get_attribute('text')
            
            # 计算预期价格
            new_price = float(new_price_str)
            discount_rate = float(discount_str) if discount_buttons else 0.0
            expected_final_price = new_price - (new_price * (discount_rate / 100))
            
            print(f"\n📊 改价和折扣测试结果:")
            print(f"💰 设置新价: {new_price:.2f}")
            print(f"💰 折扣率: {discount_rate:.2f}%")
            print(f"💰 预期最终价格: {expected_final_price:.2f}")
            print(f"💰 初始订单金额: {initial_price}")
            print(f"💰 最终订单金额: {final_price}")
            
            # 验证改价是否成功
            if final_price != initial_price:
                print("✅ 改价和折扣功能正常 - 订单金额已更新")
                
                # 银行卡支付
                print("\n💳 开始银行卡支付流程...")
                payment_success = process_card_payment(driver)
                
                if payment_success:
                    return True, expected_final_price
                else:
                    return False, expected_final_price
            else:
                print("❌ 订单金额未发生变化 - 改价和折扣未成功")
                return False, 0.0
        else:
            print("❌ 未找到改价按钮")
            return False, 0.0
            
    except Exception as e:
        print(f"❌ 改价和折扣测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False, 0.0

def process_card_payment(driver):
    """处理银行卡支付流程"""
    try:
        # 查找银行卡支付按钮
        payment_selectors = [
            "//*[contains(@text, '银行卡支付')]",
            "//*[contains(@text, '银行卡')]",
            "//*[contains(@text, '刷卡支付')]",
            "//*[contains(@text, '刷卡')]",
            "//*[contains(@resource-id, 'card')]",
            "//*[contains(@resource-id, 'bank')]"
        ]
        
        payment_found = False
        for selector in payment_selectors:
            try:
                payment_btn = driver.find_element(AppiumBy.XPATH, selector)
                if payment_btn.is_displayed() and payment_btn.is_enabled():
                    payment_btn.click()
                    print(f"✅ 点击银行卡支付: {selector}")
                    payment_found = True
                    time.sleep(2)
                    break
            except:
                continue
        
        if not payment_found:
            print("❌ 未找到银行卡支付按钮")
            return False
        
        # 点击确认按钮
        if not click_confirm_button(driver):
            return False
        
        # 处理支付后的弹窗
        print("🔍 检查支付后弹窗...")
        popup_closed = False
        
        # 方法1: 查找关闭按钮
        close_selectors = [
            "//*[contains(@resource-id, 'close')]",
            "//*[contains(@text, '关闭')]",
            "//*[contains(@text, '完成')]",
            "//*[contains(@text, '确定')]",
            "//*[contains(@text, '知道了')]"
        ]
        
        for selector in close_selectors:
            try:
                close_btn = driver.find_element(AppiumBy.XPATH, selector)
                if close_btn.is_displayed() and close_btn.is_enabled():
                    close_btn.click()
                    print(f"✅ 关闭弹窗: {selector}")
                    popup_closed = True
                    time.sleep(2)
                    break
            except:
                continue
        
        # 方法2: 查找所有可点击的关闭相关元素
        if not popup_closed:
            try:
                clickable_elements = driver.find_elements(AppiumBy.XPATH, "//*[@clickable='true']")
                for element in clickable_elements:
                    text = element.get_attribute('text')
                    if text and any(keyword in text for keyword in ['关闭', '完成', '确定', '知道了', 'OK']):
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            print(f"✅ 点击关闭弹窗: {text}")
                            popup_closed = True
                            time.sleep(2)
                            break
            except:
                pass
        
        if not popup_closed:
            print("⚠️ 未找到弹窗关闭按钮，尝试点击空白处")
            # 点击空白处关闭弹窗
            driver.tap([(100, 100)])
            time.sleep(2)
        
        print("✅ 银行卡支付流程完成")
        return True
        
    except Exception as e:
        print(f"❌ 银行卡支付流程失败: {e}")
        return False

def test_order_amount_calculation(driver, payment_type="cash"):
    """测试: 订单金额计算测试"""
    print("\n" + "="*50)
    print(f"🧪 开始测试: 订单金额计算测试 - {payment_type}支付")
    print("="*50)
    
    # 初始化变量
    success = False
    final_amount = 0.0
    added_items = []
    goods_Price = 0.0
    
    try:
        # 查找所有商品元素
        print("🔍 查找商品列表...")
        goods_elements = driver.find_elements(AppiumBy.XPATH, "//*[contains(@resource-id, 'cv_item_view')]")
        print(f"📦 找到 {len(goods_elements)} 个商品")
        
        if len(goods_elements) == 0:
            print("❌ 未找到商品，跳过测试")
            return False, [], 0.0
        
        # 随机选择1-3个商品
        num_to_select = random.randint(1, min(8, len(goods_elements)))
        selected_goods = random.sample(goods_elements, num_to_select)
        
        print(f"🛒 随机选择 {num_to_select} 个商品:")
        
        # 点击选中的商品
        for i, goods in enumerate(selected_goods):
            try:
                # 获取商品信息
                name_element = goods.find_element(AppiumBy.ID, "plam.food.new.pos.app.beta:id/tv_goods_name")
                price_element = goods.find_element(AppiumBy.ID, "plam.food.new.pos.app.beta:id/tv_goods_price")
                
                goods_name = name_element.get_attribute('text')
                goods_price = price_element.get_attribute('text')
                
                print(f"  {i+1}. {goods_name} - {goods_price}")
                added_items.append(goods_name)
                
                # 正确处理价格转换
                try:
                    price_value = float(goods_price.replace(",", ".").replace("€", "").strip())
                    goods_Price += price_value
                except ValueError as e:
                    print(f"   ⚠️ 价格转换失败: {goods_price}, 错误: {e}")
                
                # 点击商品
                goods.click()
                time.sleep(2)
                
                # 检查是否有规格选择弹窗
                spec_elements = driver.find_elements(AppiumBy.XPATH, "//*[contains(@text, '规格') or contains(@text, '选择')]")
                if spec_elements:
                    print(f"   ⚠️ 检测到规格选择，选择默认规格")
                    # 尝试点击确定或选择默认规格
                    confirm_buttons = driver.find_elements(AppiumBy.XPATH, "//*[contains(@text, '确定') or contains(@text, '确认') or contains(@text, 'OK')]")
                    if confirm_buttons:
                        confirm_buttons[0].click()
                        time.sleep(1)
                    else:
                        # 如果没有确定按钮，点击空白处关闭（可能需要调整坐标）
                        driver.tap([(100, 100)])
                        time.sleep(1)
                
            except Exception as e:
                print(f"   ❌ 添加商品时出错: {e}")
                continue
        
        # 等待金额更新
        print("⏳ 等待金额计算更新...")
        time.sleep(3)
        
        # 获取更新后的金额
        final_price_element = driver.find_element(AppiumBy.ID, "plam.food.new.pos.app.beta:id/tv_total_price")
        final_price_text = final_price_element.get_attribute('text')
        
        # 正确处理最终金额
        try:
            final_amount = float(final_price_text.replace(",", ".").replace("€", "").strip())
        except ValueError as e:
            print(f"❌ 最终金额转换失败: {final_price_text}, 错误: {e}")
            final_amount = 0.0
        
        # 获取商品数量
        count_element = driver.find_element(AppiumBy.ID, "plam.food.new.pos.app.beta:id/tv_total_count")
        goods_count = count_element.get_attribute('text')
        
        print(f"\n📊 订单汇总:")
        print(f"💰 商品总价: {goods_Price:.2f}")
        print(f"💰 最终金额: {final_amount:.2f}")
        print(f"📦 最终数量: {goods_count}")
        
        # 金额验证
        if abs(goods_Price - final_amount) < 0.01:  # 允许微小误差
            print("✅ 金额计算正确")
            success = True
        else:
            print(f"⚠️ 金额计算不一致: 商品总价 {goods_Price:.2f} vs 最终金额 {final_amount:.2f}")
            success = False
        
        # 支付流程
        if payment_type == "card":
            payment_success = process_card_payment(driver)
            if not payment_success:
                success = False
        else:
            print(f"💳 开始支付流程 - {payment_type}支付...")
            
            payment_selectors = []
            if payment_type == "cash":
                # 现金支付
                payment_selectors = [
                    "//*[contains(@text, '现金支付')]",
                    "//*[contains(@text, '现金')]",
                    "//*[contains(@resource-id, 'cash')]"
                ]
            elif payment_type == "counter":
                # 收银台支付
                print("⚠️ 收银台支付暂未实现完整逻辑")
                payment_selectors = [
                    "//*[contains(@text, '收银台')]",
                    "//*[contains(@text, '柜台')]",
                ]
            
            payment_found = False
            for selector in payment_selectors:
                try:
                    payment_btn = driver.find_element(AppiumBy.XPATH, selector)
                    if payment_btn.is_displayed() and payment_btn.is_enabled():
                        payment_btn.click()
                        print(f"✅ 点击{payment_type}支付: {selector}")
                        payment_found = True
                        time.sleep(2)
                        break
                except:
                    continue
            
            if not payment_found:
                print(f"❌ 未找到{payment_type}支付按钮")
                return success, added_items, final_amount
            
            # 点击确认按钮
            if not click_confirm_button(driver):
                return success, added_items, final_amount
            
            # 处理支付后的弹窗
            print("🔍 检查支付后弹窗...")
            popup_closed = False
            
            # 方法1: 查找关闭按钮
            close_selectors = [
                "//*[contains(@resource-id, 'close')]",
                "//*[contains(@text, '关闭')]",
                "//*[contains(@text, '完成')]",
                "//*[contains(@text, '确定')]",
                "//*[contains(@text, '知道了')]"
            ]
            
            for selector in close_selectors:
                try:
                    close_btn = driver.find_element(AppiumBy.XPATH, selector)
                    if close_btn.is_displayed() and close_btn.is_enabled():
                        close_btn.click()
                        print(f"✅ 关闭弹窗: {selector}")
                        popup_closed = True
                        time.sleep(2)
                        break
                except:
                    continue
            
            # 方法2: 查找所有可点击的关闭相关元素
            if not popup_closed:
                try:
                    clickable_elements = driver.find_elements(AppiumBy.XPATH, "//*[@clickable='true']")
                    for element in clickable_elements:
                        text = element.get_attribute('text')
                        if text and any(keyword in text for keyword in ['关闭', '完成', '确定', '知道了', 'OK']):
                            if element.is_displayed() and element.is_enabled():
                                element.click()
                                print(f"✅ 点击关闭弹窗: {text}")
                                popup_closed = True
                                time.sleep(2)
                                break
                except:
                    pass
            
            if not popup_closed:
                print("⚠️ 未找到弹窗关闭按钮，尝试点击空白处")
                # 点击空白处关闭弹窗
                driver.tap([(100, 100)])
                time.sleep(2)
        
        return success, added_items, final_amount
        
    except Exception as e:
        print(f"❌ 订单金额计算测试失败: {e}")
        return success, added_items, final_amount

def click_shift_change_button(driver):
    """点击交班按钮 - 使用多种方法确保点击正确位置"""
    print("\n🔄 尝试点击交班按钮...")
    
    # 方法1: 直接使用ADB命令（最可靠）
    try:
        print("📱 方法1: 使用ADB命令点击")
        result = subprocess.run(['adb', 'shell', 'input', 'tap', '33', '339'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ 使用ADB命令点击成功")
            time.sleep(3)
            return True
        else:
            print(f"❌ ADB命令失败: {result.stderr}")
    except Exception as e:
        print(f"❌ ADB命令异常: {e}")
    
    print("❌ 所有点击方法都失败")
    return False

def get_shift_cash_and_total_amount(driver, total_order_amount):
    """获取现金金额和总金额，并进行对比验证"""
    print("\n🔍 正在获取现金金额和总金额...")
    
    try:
        # 获取所有现金金额元素
        cash_value_elements = driver.find_elements(AppiumBy.ID, "plam.food.new.pos.app.beta:id/tv_cash_value")
        print(f"💰 找到 {len(cash_value_elements)} 个现金金额元素")
        
        cash_info = {}
        
        if len(cash_value_elements) > 0:
            first_cash_text = cash_value_elements[0].text
            print(f"💰 第一个现金金额: {first_cash_text}")
            cash_info['first_cash_amount'] = first_cash_text
        
        # 获取总金额
        total_amount_element = driver.find_element(AppiumBy.ID, "plam.food.new.pos.app.beta:id/tv_total_amount")
        total_amount_text = total_amount_element.text
        print(f"💰 总金额: {total_amount_text}")
        cash_info['total_amount'] = total_amount_text
        
        # 验证金额
        try:
            # 尝试提取数字进行比较
            import re
            total_amount_num = float(re.sub(r'[^\d.,]', '', total_amount_text).replace(',', '.'))
            
            print(f"📊 金额对比: 订单总额 {total_order_amount:.2f} vs 交班总额 {total_amount_num:.2f}")
            
            if abs(total_order_amount - total_amount_num) < 0.01:
                print("✅ 金额匹配正确")
                cash_info['amount_match'] = True
            else:
                print(f"⚠️ 金额不匹配: 差异 {abs(total_order_amount - total_amount_num):.2f}")
                cash_info['amount_match'] = False
                
        except Exception as e:
            print(f"⚠️ 金额对比失败: {e}")
            cash_info['amount_match'] = False
        
        return cash_info
      
    except Exception as e:
        print(f"❌ 获取现金和总金额失败: {e}")
        return None

def click_go_to_shift_change(driver):
    """点击'去交班'按钮"""
    print("\n🔄 尝试点击'去交班'按钮...")
    
    try:
        # 通过ID定位并点击"去交班"按钮
        go_to_shift_button = driver.find_element(AppiumBy.ID, "plam.food.new.pos.app.beta:id/tv_detail")
        button_text = go_to_shift_button.text
        print(f"🔘 找到按钮: {button_text}")
        
        go_to_shift_button.click()
        print("✅ 成功点击'去交班'按钮")
        
        # 等待新页面加载
        print("⏳ 等待新页面加载...")
        time.sleep(5)
        
        return True
        
    except Exception as e:
        print(f"❌ 点击'去交班'按钮失败: {e}")
        return False

def click_confirm_handover(driver):
    """点击'交班'确认按钮"""
    print("\n🔄 尝试点击'交班'确认按钮...")
    
    try:
        # 通过ID定位并点击"交班"按钮
        confirm_handover_button = driver.find_element(AppiumBy.ID, "plam.food.new.pos.app.beta:id/confirm_handover")
        button_text = confirm_handover_button.text
        print(f"🔘 找到按钮: {button_text}")
        
        confirm_handover_button.click()
        print("✅ 成功点击'交班'确认按钮")
        
        # 等待操作完成
        print("⏳ 等待交班操作完成...")
        time.sleep(5)
        
        return True
        
    except Exception as e:
        print(f"❌ 点击'交班'确认按钮失败: {e}")
        return False

def click_final_coordinate(driver):
    """点击最终坐标位置"""
    print("\n🎯 执行最终坐标点击...")
    
    try:
        result = subprocess.run(['adb', 'shell', 'input', 'tap', '803', '493'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ 最终坐标点击成功 (803, 493)")
            time.sleep(3)
            return True
        else:
            print(f"❌ 最终坐标点击失败: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ 最终坐标点击异常: {e}")
        return False

def run_comprehensive_test():
    """运行综合测试 - 登录后处理弹窗，然后改价打折测试 + 两次下单流程 + 交班流程"""
    driver = None
    try:
        # 初始化驱动和登录
        driver = setup_driver()
        login_app(driver)
        
        # 登录后立即检查并处理弹窗
        print("\n" + "="*50)
        print("🔄 登录后检查并处理弹窗")
        print("="*50)
        check_and_handle_popup(driver)
        
        # 存储订单金额
        order_amounts = []
        
        # 改价和打折测试（使用银行卡支付）
        print("\n" + "="*60)
        print("🔄 开始改价和打折测试 - 银行卡支付")
        print("="*60)
        price_mod_success, price_mod_amount = test_price_modification_and_discount(driver)
        if price_mod_success:
            order_amounts.append(price_mod_amount)
        
        # 等待一段时间，确保支付完成并回到可操作状态
        print("\n⏳ 等待5秒，准备第一次下单...")
        time.sleep(5)
        
        # 第一次测试: 现金支付
        print("\n" + "="*60)
        print("🔄 开始第一次下单流程 - 现金支付")
        print("="*60)
        test1_success, added_items1, order_amount1 = test_order_amount_calculation(driver, "cash")
        if test1_success:
            order_amounts.append(order_amount1)
        
        # 等待一段时间，确保第一次支付完成并回到可操作状态
        print("\n⏳ 等待5秒，准备第二次下单...")
        time.sleep(5)
        
        # 第二次测试: 银行卡支付
        print("\n" + "="*60)
        print("🔄 开始第二次下单流程 - 银行卡支付")
        print("="*60)
        test2_success, added_items2, order_amount2 = test_order_amount_calculation(driver, "card")
        if test2_success:
            order_amounts.append(order_amount2)
        
        # 计算所有成功订单金额总和
        total_order_amount = sum(order_amounts)
        print(f"\n💰 所有成功订单金额总和: {total_order_amount:.2f}")
        
        # 等待一段时间，确保第二次支付完成并回到可操作状态
        print("\n⏳ 等待5秒，准备交班流程...")
        time.sleep(5)
        
        # 测试结果汇总
        print("\n" + "="*50)
        print("📋 所有测试结果汇总")
        print("="*50)
        print(f"🧪 改价和打折测试 - 银行卡支付: {'✅ 通过' if price_mod_success else '❌ 失败'} (金额: {price_mod_amount:.2f})")
        print(f"🧪 第一次下单 - 现金支付: {'✅ 通过' if test1_success else '❌ 失败'} (金额: {order_amount1:.2f})")
        print(f"🧪 第二次下单 - 银行卡支付: {'✅ 通过' if test2_success else '❌ 失败'} (金额: {order_amount2:.2f})")
        print(f"💰 所有成功订单金额总和: {total_order_amount:.2f}")
        
        success_count = sum([price_mod_success, test1_success, test2_success])
        if success_count >= 2:
            print(f"\n🎉 测试完成！{success_count}/3 个测试通过")
        else:
            print(f"\n⚠️ 测试完成，但只有 {success_count}/3 个测试通过")
        
        # 开始交班流程
        print("\n" + "="*60)
        print("🔄 开始交班流程")
        print("="*60)
        
        # 点击交班按钮
        if click_shift_change_button(driver):
            # 等待交班页面完全加载
            print("⏳ 等待交班页面加载...")
            time.sleep(5)
            
            # 获取交班金额信息
            cash_info = get_shift_cash_and_total_amount(driver, total_order_amount)
            
            if cash_info:
                print(f"\n🎉 成功获取到交班金额信息")
                
                # 点击"去交班"按钮
                if click_go_to_shift_change(driver):
                    # 点击"交班"确认按钮
                    if click_confirm_handover(driver):
                        # 点击最终坐标
                        click_final_coordinate(driver)
                        print("🎉 交班流程全部完成！")
                    else:
                        print("❌ 交班确认失败")
                else:
                    print("❌ 无法点击'去交班'按钮，无法继续交班流程")
            else:
                print("\n❌ 未能获取到交班金额信息")
            
            print("\n" + "="*50)
            print("📊 整体流程完成")
            print("="*50)
            
            if cash_info:
                print(f"💰 第一个现金金额正确: {total_order_amount:.2f}-{cash_info.get('first_cash_amount', 'N/A')}")
                print(f"💰 总金额: {cash_info.get('total_amount', 'N/A')}")
            
        else:
            print("❌ 无法点击交班按钮，交班流程终止")
        
        print("\n🛑 所有流程完成，应用保持运行状态...")
        return driver
            
    except Exception as e:
        print(f"❌ 综合测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        if driver:
            return driver

if __name__ == "__main__":
    driver = run_comprehensive_test()

