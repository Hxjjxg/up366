import os
from js2json import convert_js_to_json

def process_all_question_data():
    # 获取questions文件夹的绝对路径
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    questions_dir = os.path.join(base_dir, "questions")
    extracted_dir = os.path.join(base_dir, "extracted")
    
    # 确保extracted文件夹存在
    if not os.path.exists(extracted_dir):
        os.makedirs(extracted_dir)
    
    # 用于记录处理的文件数量
    count = 1
    
    # 遍历questions目录下的所有文件夹
    for folder_name in os.listdir(questions_dir):
        folder_path = os.path.join(questions_dir, folder_name)
        
        # 确保是文件夹
        if os.path.isdir(folder_path):
            js_file = os.path.join(folder_path, "questionData.js")
            
            # 检查questionData.js是否存在
            if os.path.exists(js_file):
                # 生成输出文件名
                output_file = os.path.join(extracted_dir, f"{count}.json")
                
                # 转换文件
                success, message = convert_js_to_json(js_file, output_file)
                print(f"处理文件夹 {folder_name}: {message}")
                
                if success:
                    count += 1

if __name__ == "__main__":
    process_all_question_data()
    print("处理完成！")
