import pytest,os,allure

if __name__ == '__main__':
    pytest.main(["-s","-v","--capture=sys","Test_demo1.py","--clean-alluredir","--alluredir=./allure-results"])
    os.system(r"allure generate --lang zh -c -o  ./测试报告")



# from openai import OpenAI
# openai = OpenAI()
#
# openai.api_key =""
# openai.app_id =""
            

