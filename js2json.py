import json
import os

def convert_js_to_json(input_file, output_file=None):
    """
    将JavaScript文件中的变量转换为JSON文件
    
    参数:
        input_file (str): 输入JS文件的路径
        output_file (str, optional): 输出JSON文件的路径。如果不指定，将基于输入文件名生成
        
    返回:
        tuple: (bool, str) - (是否成功, 结果消息或错误信息)
    """
    try:
        # 如果没有指定输出文件，则使用输入文件名（改扩展名为.json）
        if output_file is None:
            output_file = os.path.splitext(input_file)[0] + '.json'
            
        # 读取原始文件
        with open(input_file, "r", encoding="utf-8") as f:
            content = f.read().strip()
            
        # 去掉开头的 "var pageConfig = " 和结尾的分号（如果有）
        if content.startswith("var pageConfig="):
            content = content[len("var pageConfig="):].strip()
        
            
        # 解析 JSON
        data = json.loads(content)
        
        # 格式化输出到新文件
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
            
        return True, f"成功将 {input_file} 转换为 {output_file}"
        
    except FileNotFoundError:
        return False, f"找不到输入文件: {input_file}"
    except json.JSONDecodeError as e:
        return False, f"JSON解析错误: {str(e)}"
    except Exception as e:
        return False, f"发生错误: {str(e)}"

# 如果直接运行此文件（而不是作为模块导入）
if __name__ == "__main__":
    success, message = convert_js_to_json("1.js", "output.json")
    print(message)
