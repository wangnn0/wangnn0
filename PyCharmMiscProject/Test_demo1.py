import os,allure

import pytest
import requests


def setup_module():
        print("setup_module")
def teardown_module():
        print("teardown_module")





@pytest.mark.api
def test_demo2():
        raw = requests.get('http://httpbin.org/get').json()

        print(raw)
        print(type(raw))
        return raw["origin"]



def setup_function():
        print("setup_function")
def teardown_function():
        print("teardown_function")

@pytest.mark.parametrize("aa",[[test_demo2()]])
def test_demo(aa):
        print("test_demo",aa)





class TestDemo:

        def setup_class(self):
                print("setup_class")
        def teardown_class(self):
                print("teardown_class")

        def setup(self):
                print("setup")


        def teardown(self):
                print("teardown")
        def test_demo(self):
                print("test_demo")
        def test_demo2(self):
                print("test_demo2")





# if __name__ == '__main__':
    # pytest.main(["-s","-v","--capture=sys","Test_demo1.py","--clean-alluredir","--alluredir=./allure-results"])
    # os.system(r"allure generate -c -o ./测试报告")