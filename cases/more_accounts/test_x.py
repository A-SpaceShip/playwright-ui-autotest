"""
整个项目中可以用的上下文用3个
page  用例中直接传page，默认使用登录后的context上下文创建的page对象
login_context  专门针对登录的用例创建的上下文，与其他环境隔离
admin_context  针对admin用户登录后的上下文环境
"""
from playwright.sync_api import BrowserContext, Page
import pytest
import uuid
from pages.add_project_page import AddProjectPage
from pages.project_list_page import ProjectListPage


class TestMoreAccounts:

    @pytest.fixture(autouse=True)
    def start_for_each(self, admin_context: BrowserContext):
        print("for each--start: admin 打开添加项目页")
        self.admin_page = admin_context.new_page()
        self.admin_add = AddProjectPage(self.admin_page)
        self.admin_add.navigate()
        yield
        print("for each--end: 后置操作")
        self.admin_page.close()

    def test_delete_project(self):
        """
        当前站点权限限制：
        py 账号能看项目但删除返回 403，admin 看不到 py 创建的项目；
        改为 admin 账号完成“创建 → 搜索 → 删除”链路。
        """
        test_project_name = str(uuid.uuid4()).replace('-', '')[:25]
        self.admin_add.fill_project_name(test_project_name)
        self.admin_add.fill_publish_app("xx")
        self.admin_add.fill_project_desc("xxx")
        with self.admin_page.expect_navigation(url="**/list_project.html"):
            self.admin_add.click_save_button()

        admin_list = ProjectListPage(self.admin_page)
        admin_list.search_project(test_project_name)
        with self.admin_page.expect_request("**/api/project**"):
            admin_list.click_search_button()
        self.admin_page.wait_for_timeout(2000)

        row = self.admin_page.locator("//tbody/tr", has_text=test_project_name)
        assert row.count() == 1, f"搜索结果不是 1 行，实际 {row.count()} 行"
        row.get_by_title("删除").click()

        with self.admin_page.expect_response("**/api/project**") as resp:
            admin_list.locator_boot_box_accept.click()
        assert resp.value.status == 200
