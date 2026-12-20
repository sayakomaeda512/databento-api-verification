# **Databento API Verification & Automation Guide (Linux / Python)**


# **📌 Overview / 検証の目的**

To understand Databento's market data delivery workflow, API authentication, and developer onboarding experience from a technical support perspective, I conducted hands-on verification using the Databento Python client (databento) and Bash automation scripts on Ubuntu Linux (WSL2).
This repository documents a clean, modular setup separating environment validation (Bash) from API data retrieval (Python), ensuring API keys are safely managed via OS environment variables without hardcoding credentials.

Databentoのマーケットデータ配信フロー、API認証、および開発者オンボーディング体験をテクニカルサポートの視点から理解するため、Ubuntu Linux（WSL2）環境で Databento Pythonクライアント（databento） と Bash自動化スクリプト を用いた動作検証を行いました。APIキーをコードに直書きせずOSの環境変数で安全に管理しつつ、環境チェック（Bash）とデータ取得処理（Python）を疎結合に分離した実用的な構成をまとめています。

• Environment: Ubuntu Linux (WSL2) / Python 3 (databento, pandas) / Bash (set -euo pipefail)

<br>

# **📂 Repository Structure / 構成一覧**

* run_fetch.sh (Wrapper & Environment Validation)
	* Bash wrapper script with strict error handling (set -euo pipefail) that verifies the DATABENTO_API_KEY environment variable, configures query parameters (DB_DATASET, DB_SYMBOL, DB_SCHEMA, date ranges), and invokes the Python client.
	* 環境変数 DATABENTO_API_KEY の未設定チェックと検索パラメータの設定を行い、Pythonスクリプトを安全に呼び出すBashラッパースクリプト。
* fetch_data.py (Historical Data Retrieval)
	* Python script utilizing db.Historical() to fetch historical OHLCV market data (e.g., AAPL from XNAS.ITCH), convert binary DBN responses into a readable pandas DataFrame, and handle API exceptions gracefully.
	* db.Historical() を用いてヒストリカル市場データ（Nasdaq XNAS.ITCH の AAPL 日足データなど）を取得し、pandas DataFrame形式へ変換・エラーハンドリングを行うPythonスクリプト。

<br>

# **💡 Key Technical Insights for Customer Support / サポート・導入視点の気づき**
1. Zero-Hardcoding Authentication (DATABENTO_API_KEY)
	* Initializing db.Historical() without explicit arguments automatically reads DATABENTO_API_KEY from OS environment variables, preventing accidental credential leaks in version control (Git).
	* 引数なしで db.Historical() を呼び出すことで、OS環境変数 DATABENTO_API_KEY を自動読み込みでき、GitHub等へのAPIキー誤流出（ハードコーディング）を防止できます。
2. Pre-Flight Validation in Wrapper Scripts
	* Checking [[ -z "${DATABENTO_API_KEY:-}" ]] in Bash before executing Python provides clear, actionable guidance to users immediately rather than exposing raw Python stack traces.
	* Python実行前にBash側で環境変数の有無をチェックすることで、長いスタックトレースではなく「何をすべきか」を即座にユーザーへ案内できます。
3. Virtual Environment Isolation (venv)
	* On modern Ubuntu distributions (PEP 668), isolating dependencies (databento, pandas) inside a dedicated venv avoids system-wide package conflicts and ModuleNotFoundError issues during onboarding.
	* モダンなUbuntu環境では、専用の仮想環境（venv）内にライブラリを隔離することで、OS標準環境の保護と導入時のパス・依存関係トラブルを防止できます。
4. Parameterization via Environment Variables
	* Decoupling query parameters (DB_SYMBOL, DB_START_DATE, etc.) from the core Python logic allows developers and support engineers to reproduce issues across different tickers or timeframes without modifying source code.
	* 銘柄や日付などの検索条件を環境変数として外出しにすることで、ソースコードを書き換えずに別銘柄や別期間のトラブル再現テストが容易に行えます。

<br>

# **🚀 Quick Start / 実行手順**
bash  
**1. Create and activate virtual environment**  
&emsp;python3 -m venv venv  
&emsp;source venv/bin/activate  
&emsp;pip install databento pandas  

**2. Set your Databento API key securely**  
&emsp;export DATABENTO_API_KEY="your_api_key_here"  

**3. Grant execution permission and run**  
&emsp;chmod +x run_fetch.sh  
&emsp;./run_fetch.sh  
&emsp;Use code with caution.  
