#属性集：
attributes = [
    ['Sunny', 'Rainy'],
    ['Warm', 'Cold'],
    ['Normal', 'High'],
    ['Strong', 'Light'],
    ['Warm', 'Cool'],
    ['Same', 'Change']
]
#训练集
examples=[
    [['Sunny', 'Warm', 'Normal', 'Strong', 'Warm', 'Same'], True],
    [['Sunny', 'Warm', 'High', 'Strong', 'Warm', 'Same'], True],
    [['Rainy','Cold','High','Strong','Warm','Change'], False],
    [['Sunny','Warm','High','Strong','Cool','Change'],True]
]
def agree(h,e,elable):
    for i in range(len(h)):
        if h[i]!='?' and h[i]!=e[i]:
            return not elable
    return elable
def is_special_than(h1,h2,strict=False):
    for i in range(len(h1)):
        if h1[i] !=h2[i] and h2[i]!='?':
            return False
    return True
def is_general_than(h1,h2,strict=False):
    for i in range(len(h1)):
        if h1[i]!=h2[i] and h1[i]!='?':
            return False
    return True
def min_generalize(h,e):
    new_h=[]
    for i in range(len(h)):
        if h[i]=='$':
            new_h.append(e[i])
        elif h[i]!=e[i]:
            new_h.append('?')
        else :
            new_h.append(h[i])
    return new_h
def min_specialize(h):
    for i in range(len(h)):
        if h[i]=='?':
            for val in attributes[i]:
                new_h=h.copy()
                new_h[i]=val
                yield new_h
def find_S(examples):     
    h = ['$']*len(attributes)  # 初始化最特殊假设     
    for e in examples:         
        if not e[1]:  # 跳过负例             
            continue 
        h=min_generalize(h,e[0])
    return h 
def generate_SG(examples):
    # 初始化 S 集合为最特殊假设
    S = [['$'] * len(attributes)]
    # 初始化 G 集合为最一般假设
    G = [['?'] * len(attributes)]
    
    for example in examples:
        e, label = example[0], example[1]
        
        if label:  # 正例处理
            # 1. 移除 G 中不覆盖当前正例的假设
            G = [g for g in G if agree(g, e, True)]
            
            # 2. 泛化 S 中的假设
            new_S = []
            for s in S:
                if not agree(s, e, True):
                    new_s = min_generalize(s, e)
                    new_S.append(new_s)
                else:
                    new_S.append(s)
            
            # 3. 去重
            new_S = [list(x) for x in set(tuple(x) for x in new_S)]
            
            # 4. 剪枝 S：移除不被任何 G 假设覆盖的假设
            S = [s for s in new_S if any(is_general_than(g, s) for g in G)]
        else:  # 负例处理
            # 1. 移除 S 中覆盖当前负例的假设
            S = [s for s in S if agree(s, e, False)]
            
            # 2. 特化 G 中的假设
            new_G = []
            for g in G:
                if not agree(g, e, False):  # 如果 G 中的假设覆盖了负例
                    # 生成所有可能的特化假设
                    for i in range(len(g)):
                        if g[i] == '?':
                            for val in attributes[i]:
                                if val != e[i]:  # 特化后不覆盖负例
                                    new_g = g.copy()
                                    new_g[i] = val
                                    new_G.append(new_g)
            
            # 3. 去重
            new_G = [list(x) for x in set(tuple(x) for x in new_G)]
            
            # 4. 剪枝 G：移除不覆盖任何 S 假设的假设
            G = [g for g in new_G if any(is_general_than(g, s) for s in S)]
    
    return S, G

def generate_VS(S, G):
    """
    生成变型空间（Version Space），即所有与数据一致的假设
    
    参数：
    - S (list): 最特殊假设集合
    - G (list): 最一般假设集合
    
    输出：
    - list: 变型空间中的假设列表（格式为 [[属性值], ...]）
    """
    vs = []
    
    # 生成所有可能的假设
    def generate_hypotheses(index, current):
        if index == len(attributes):
            vs.append(current.copy())
            return
        
        # 对于当前属性，尝试所有可能的值（包括通配符'?'）
        # 注意：这里我们使用attributes[index]来获取该属性的所有可能值
        for val in ['?'] + attributes[index]:
            current.append(val)
            generate_hypotheses(index + 1, current)
            current.pop()
    
    # 生成所有可能的假设
    generate_hypotheses(0, [])
    
    # 过滤：只保留那些比至少一个S假设更一般且比至少一个G假设更特殊的假设
    filtered_vs = []
    for h in vs:
        # 检查h是否比至少一个S假设更一般
        is_general_enough = any(is_general_than(h, s) for s in S)
        # 检查h是否比至少一个G假设更特殊
        is_special_enough = any(is_special_than(h, g) for g in G)
        if is_general_enough and is_special_enough:
            filtered_vs.append(h)
    
    return filtered_vs

def test_it():
    print("测试Find_S算法：：：")
    result = find_S(examples)
    print(f"Find_S算法结果：{result}")
    print()
    
    print("测试Generate_SG算法：：：")
    S, G = generate_SG(examples)
    print("S集：")
    for s in S:
        print(f" {s}")
    print("G集：")
    for g in G:
        print(f" {g}")
    print()
    
    print("测试Generate_VS算法：：：")
    vs = generate_VS(S, G)
    print("VS集：")
    for h in vs:
        print(f" {h}")
    print()

#添加示例
    new_example = [['Sunny', 'Cold', 'Normal', 'Strong', 'Warm', 'Same'], True]
    new_examples = examples + [new_example]
    new_S, new_G = generate_SG(new_examples)
    print("添加示例后S集：")
    for s in new_S:
        print(f" {s}")
    print("添加示例后G集：")
    for g in new_G:
        print(f" {g}")
if __name__ == "__main__":
    test_it()