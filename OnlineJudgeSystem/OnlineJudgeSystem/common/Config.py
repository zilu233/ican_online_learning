#!/usr/bin/env python3
# -*- coding:utf-8 -*-
import os

connect_dict_windows_config = dict(host='127.0.0.1', port=3306, user='root', password='123456', database='onlinejudgesystem', charset='utf8')

# AI provider configuration. Secrets MUST be provided via environment variables
# (set KIMI_API_KEY before running; never commit API keys to source control).
# Example env vars: KIMI_API_KEY, KIMI_ENDPOINT, DEEPSEEK_API_KEY, DEEPSEEK_ENDPOINT
AI_PROVIDERS = {
	'kimi': {
		# default to a reachable Moonshot/Kimi host (can be overridden with KIMI_ENDPOINT env var)
		'endpoint': os.environ.get('KIMI_ENDPOINT', 'https://api.moonshot.cn'),
		'api_key': os.environ.get('KIMI_API_KEY', ''),
		'timeout': int(os.environ.get('KIMI_TIMEOUT', '10')),
    'model': os.environ.get('KIMI_MODEL', 'moonshot-v1-auto'),
	},
	'deepseek': {
		'endpoint': os.environ.get('DEEPSEEK_ENDPOINT', 'https://api.deepseek.example/v1/query'),
		'api_key': os.environ.get('DEEPSEEK_API_KEY', ''),
		'timeout': int(os.environ.get('DEEPSEEK_TIMEOUT', '10')),
	}
}

# Default provider if none specified
DEFAULT_AI_PROVIDER = os.environ.get('DEFAULT_AI_PROVIDER', 'kimi')