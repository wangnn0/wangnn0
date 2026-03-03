import yaml

data = {
        "自负床":["123"],
        "数组":[1,2,3]
}

f = open("data.yaml",'w',encoding='utf-8')
yaml.dump(data, f,allow_unicode=True,sort_keys=False)