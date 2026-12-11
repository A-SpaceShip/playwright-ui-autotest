import os
import shutil

import pytest

if __name__ == '__main__':
    pytest.main(['--alluredir', './reports'])

    allure = shutil.which('allure')
    if allure:
        os.system(f'"{allure}" generate ./reports -o ./allure_report --clean')
    else:
        print('未检测到 Allure CLI，用例已执行，跳过报告生成')
