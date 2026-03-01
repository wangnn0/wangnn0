import pytest,requests



from xToolkit import xfile

shuj = xfile.read("shuj.txt").excel_to_dict(sheet=1)


@pytest.mark.parametrize("cin_info",shuj)
def test_jiek(cin_info):
    raw = requests.request(
        url=cin_info["url"],
        params=cin_info["params"],
        data=cin_info["data"],
        headers=cin_info["user-agent":"Mozilla/5.0"]
    )






