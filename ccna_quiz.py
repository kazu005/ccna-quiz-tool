import random

# CCNAの頻出問題を辞書形式で作成
# 自分でどんどん問題を追加できます！
quiz_data = {
    "SSHのポート番号は？": "22",
    "Telnetのポート番号は？": "23",
    "DNSのポート番号は？": "53",
    "HTTPのポート番号は？": "80",
    "HTTPSのポート番号は？": "443",
}

def start_quiz():
    questions = list(quiz_data.keys())
    random.shuffle(questions) # 問題をシャッフル
    
    score = 0
    print("--- CCNA 暗記確認ツール (Python版) ---")
    
    for q in questions:
        print(f"\n問題: {q}")
        user_answer = input("答えを入力してください: ")
        
        if user_answer == quiz_data[q]:
            print("◎ 正解です！")
            score += 1
        else:
            print(f"× 残念。正解は {quiz_data[q]} でした。")
            
    print(f"\n--- 結果: {len(questions)}問中 {score}問正解 ---")

if __name__ == "__main__":
    start_quiz()