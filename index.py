# ------------------------------------------------------------
# Telegram UserID to Info API - Nexxon Hackers Edition
# Developed by: Creator Shyamchand & Ayan
# Organization: CEO & Founder Of - Nexxon Hackers
# Data Source: OpenOSINT Telegram Resolver
# ------------------------------------------------------------

from flask import Flask, request, jsonify, render_template_string
import requests
from collections import OrderedDict
import re
import json
from datetime import datetime

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False

# ---------------- CONFIG ----------------
COPYRIGHT_STRING = "Creator Shyamchand & Ayan - CEO & Founder Of - Nexxon Hackers"
API_BASE_URL = "https://abhigyan-codes-tg-to-number-api.onrender.com"

DESIRED_ORDER = [
    "telegram_userid", "phone_number", "country", "country_code",
    "success", "response_time", "checked_at"
]

# ---------------- HTML TEMPLATE ----------------
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=yes">
<title>Telegram UserID to Info API - Nexxon Hackers</title>
<script src="https://cdn.tailwindcss.com/3.4.16"></script>
<link href="https://cdnjs.cloudflare.com/ajax/libs/remixicon/4.6.0/remixicon.min.css" rel="stylesheet">
<link href="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/themes/prism-tomorrow.min.css" rel="stylesheet">
<script src="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/prism.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/components/prism-python.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/components/prism-java.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/components/prism-cpp.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/components/prism-php.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/components/prism-javascript.min.js"></script>
<script>tailwind.config={theme:{extend:{colors:{primary:'#0088cc',secondary:'#006699',accent:'#00aaff'},borderRadius:{'none':'0px','sm':'4px',DEFAULT:'8px','md':'12px','lg':'16px','xl':'20px','2xl':'24px','3xl':'32px','full':'9999px','button':'8px'}}}}</script>
<style>
:root { --primary: #0088cc; --secondary: #006699; }
.gradient-bg { background: linear-gradient(135deg, #0088cc 0%, #006699 50%, #004d77 100%); }
.gradient-card { background: linear-gradient(135deg, #e0f2fe 0%, #bae6fd 100%); }
.glass-effect { backdrop-filter: blur(10px); background: rgba(255,255,255,0.85); }
.endpoint-card { transition: all 0.3s ease; border-left: 4px solid var(--primary); }
.endpoint-card:hover { transform: translateX(4px); box-shadow: 0 20px 25px -5px rgba(0,136,204,0.2); }
.code-block { max-height: 400px; overflow-y: auto; }
pre { margin: 0 !important; border-radius: 8px !important; }
.tab-btn { transition: all 0.2s; cursor: pointer; }
.tab-btn.active { background: #0088cc !important; color: white !important; box-shadow: 0 4px 6px -1px rgba(0,136,204,0.3); }
.pulse { animation: pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite; }
@keyframes pulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.5; } }
.json-viewer { background: #1e1e1e; border-radius: 8px; padding: 16px; overflow-x: auto; font-family: 'Monaco','Menlo',monospace; font-size: 13px; max-height: 500px; }
.json-key { color: #9cdcfe; } .json-string { color: #ce9178; } .json-number { color: #b5cea8; }
.hover-scale { transition: transform 0.2s; }
.hover-scale:hover { transform: scale(1.05); }
.tg-icon { filter: drop-shadow(0 4px 6px rgba(0,136,204,0.3)); }
</style>
</head>
<body class="bg-gradient-to-br from-cyan-50 via-white to-blue-50 min-h-screen">
<main class="pt-4 md:pt-8 pb-8 md:pb-12 px-3 md:px-4 max-w-7xl mx-auto">
    
    <!-- Floating Header -->
    <header class="text-center py-6 md:py-10">
        <div class="relative inline-block">
            <div class="absolute inset-0 gradient-bg rounded-full blur-2xl opacity-30 pulse"></div>
            <div class="relative tg-icon mx-auto mb-4 md:mb-6">
                <svg class="w-16 h-16 md:w-24 md:h-24" viewBox="0 0 24 24" fill="url(#tgGradient)">
                    <defs>
                        <linearGradient id="tgGradient" x1="0%" y1="0%" x2="100%" y2="100%">
                            <stop offset="0%" style="stop-color:#0088cc"/>
                            <stop offset="100%" style="stop-color:#006699"/>
                        </linearGradient>
                    </defs>
                    <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm4.64 6.8c-.15 1.58-.8 5.42-1.13 7.19-.14.75-.42 1-.68 1.03-.58.05-1.02-.38-1.58-.75-.88-.58-1.38-.94-2.23-1.5-.99-.65-.35-1.01.22-1.59.15-.15 2.71-2.48 2.76-2.69.01-.03.01-.14-.07-.2-.08-.06-.19-.04-.27-.02-.12.02-1.96 1.25-5.54 3.66-.52.36-1 .53-1.42.52-.47-.01-1.37-.26-2.03-.48-.82-.27-1.47-.42-1.41-.88.03-.24.36-.49 1.02-.74 3.98-1.73 6.63-2.87 7.96-3.42 3.79-1.58 4.58-1.85 5.09-1.86.11 0 .37.03.54.17.14.12.18.28.2.45-.01.06.01.24 0 .38z"/>
                </svg>
            </div>
        </div>
        <h1 class="text-3xl md:text-5xl font-extrabold text-gray-900 mb-2">
            <span class="gradient-bg bg-clip-text text-transparent">Telegram UserID to Info</span>
        </h1>
        <p class="text-base md:text-xl text-gray-600 mb-2">Get Phone Number & Country from Telegram User ID</p>
        <p class="text-xs md:text-md text-gray-500">📱 OSINT Tool • Real-time Lookup • No Login Required</p>
        <div class="mt-3 md:mt-4 inline-flex flex-wrap justify-center gap-1 md:gap-2">
            <span class="px-2 md:px-3 py-1 bg-green-100 text-green-700 rounded-full text-xs md:text-sm font-medium"><i class="ri-check-line mr-1"></i>100% Free</span>
            <span class="px-2 md:px-3 py-1 bg-blue-100 text-blue-700 rounded-full text-xs md:text-sm font-medium"><i class="ri-key-2-line mr-1"></i>No API Key</span>
            <span class="px-2 md:px-3 py-1 bg-purple-100 text-purple-700 rounded-full text-xs md:text-sm font-medium"><i class="ri-shield-check-line mr-1"></i>OSINT Verified</span>
            <span class="px-2 md:px-3 py-1 bg-orange-100 text-orange-700 rounded-full text-xs md:text-sm font-medium"><i class="ri-flashlight-line mr-1"></i>Fast Response</span>
        </div>
    </header>

    <!-- Live Test Section -->
    <section class="mb-8 md:mb-12 bg-white rounded-3xl p-4 md:p-8 shadow-xl border border-cyan-100 glass-effect">
        <div class="flex items-center gap-2 mb-4 md:mb-6">
            <div class="w-2 h-2 bg-green-500 rounded-full pulse"></div>
            <h2 class="text-lg md:text-2xl font-bold text-gray-900">🔍 Live API Test</h2>
        </div>
        
        <div class="flex flex-col sm:flex-row gap-3 mb-4">
            <div class="flex-1 relative">
                <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                    <i class="ri-user-search-line text-gray-400"></i>
                </div>
                <input type="text" id="useridInput" placeholder="Enter Telegram User ID (e.g., 7577849048)" 
                       class="w-full pl-10 pr-4 py-3 md:py-4 border-2 border-gray-200 rounded-xl focus:border-cyan-500 focus:ring-2 focus:ring-cyan-200 outline-none text-sm md:text-base transition"
                       value="7577849048"
                       oninput="this.value = this.value.replace(/[^0-9]/g, '')">
            </div>
            <button id="searchBtn" class="gradient-bg text-white px-6 md:px-8 py-3 md:py-4 rounded-xl font-semibold hover:shadow-xl transition hover-scale flex items-center justify-center gap-2 text-sm md:text-base">
                <i class="ri-search-line"></i>
                <span>Lookup User</span>
            </button>
        </div>
        
        <!-- Quick Test -->
        <div class="flex gap-2 mb-4 flex-wrap">
            <span class="text-xs text-gray-500 font-medium py-1"><i class="ri-flashlight-line"></i> Try:</span>
            <button onclick="document.getElementById('useridInput').value='7577849048'; document.getElementById('searchBtn').click()" 
                    class="text-xs bg-cyan-50 hover:bg-cyan-100 px-3 py-1.5 rounded-full text-cyan-700 transition border border-cyan-200 font-medium hover-scale">
                User 1
            </button>
            <button onclick="document.getElementById('useridInput').value='1234567890'; document.getElementById('searchBtn').click()" 
                    class="text-xs bg-cyan-50 hover:bg-cyan-100 px-3 py-1.5 rounded-full text-cyan-700 transition border border-cyan-200 font-medium hover-scale">
                User 2
            </button>
        </div>
        
        <!-- Response Area -->
        <div id="responseContainer" class="hidden">
            <div class="flex items-center justify-between mb-3">
                <div class="flex items-center gap-2">
                    <div class="w-3 h-3 bg-green-500 rounded-full"></div>
                    <span class="text-sm font-semibold text-gray-700">API Response</span>
                    <span id="responseTime" class="text-xs text-gray-400"></span>
                </div>
                <button id="copyBtn" class="text-xs bg-cyan-50 hover:bg-cyan-100 text-cyan-600 px-3 py-1.5 rounded-lg transition flex items-center gap-1 font-medium">
                    <i class="ri-file-copy-line"></i> Copy JSON
                </button>
            </div>
            <pre id="responseDisplay" class="json-viewer"></pre>
        </div>
        
        <div id="loadingIndicator" class="hidden text-center py-8">
            <div class="inline-block w-10 h-10 border-4 border-cyan-200 border-t-cyan-600 rounded-full animate-spin"></div>
            <p class="mt-3 text-gray-500 font-medium">Resolving Telegram User ID...</p>
        </div>
        
        <div id="errorDisplay" class="hidden bg-red-50 border-2 border-red-200 rounded-xl p-4 text-red-700">
            <div class="flex items-center gap-2"><i class="ri-error-warning-line text-xl"></i><span class="font-semibold">Error</span></div>
            <p id="errorMessage" class="text-sm mt-1"></p>
        </div>
    </section>

    <!-- Stats Grid -->
    <section class="mb-8 md:mb-12 grid grid-cols-2 md:grid-cols-4 gap-3 md:gap-4">
        <div class="bg-white rounded-xl p-3 md:p-4 shadow-sm text-center border border-cyan-100">
            <i class="ri-user-line text-cyan-500 text-2xl md:text-3xl"></i>
            <p class="text-lg md:text-2xl font-bold text-gray-900">900M+</p>
            <p class="text-xs text-gray-500">Telegram Users</p>
        </div>
        <div class="bg-white rounded-xl p-3 md:p-4 shadow-sm text-center border border-cyan-100">
            <i class="ri-earth-line text-cyan-500 text-2xl md:text-3xl"></i>
            <p class="text-lg md:text-2xl font-bold text-gray-900">100+</p>
            <p class="text-xs text-gray-500">Countries</p>
        </div>
        <div class="bg-white rounded-xl p-3 md:p-4 shadow-sm text-center border border-cyan-100">
            <i class="ri-shield-check-line text-green-500 text-2xl md:text-3xl"></i>
            <p class="text-lg md:text-2xl font-bold text-gray-900">OSINT</p>
            <p class="text-xs text-gray-500">Verified</p>
        </div>
        <div class="bg-white rounded-xl p-3 md:p-4 shadow-sm text-center border border-cyan-100">
            <i class="ri-timer-line text-orange-500 text-2xl md:text-3xl"></i>
            <p class="text-lg md:text-2xl font-bold text-gray-900">&lt;1s</p>
            <p class="text-xs text-gray-500">Response Time</p>
        </div>
    </section>

    <!-- API Documentation -->
    <section class="mb-8 md:mb-12">
        <h2 class="text-2xl md:text-3xl font-bold text-gray-900 mb-4 md:mb-6 text-center">
            <span class="gradient-bg bg-clip-text text-transparent">📡 API Documentation</span>
        </h2>
        
        <!-- Main Endpoint -->
        <div class="bg-white rounded-2xl p-4 md:p-6 shadow-lg mb-4 md:mb-6 endpoint-card">
            <div class="flex items-center justify-between mb-3 md:mb-4">
                <div class="flex items-center gap-2 md:gap-3">
                    <span class="w-10 h-10 gradient-bg rounded-xl flex items-center justify-center text-white text-lg">🔍</span>
                    <div>
                        <h3 class="text-lg md:text-xl font-bold text-gray-900">Resolve Telegram User ID</h3>
                        <p class="text-xs md:text-sm text-gray-500">Get phone number & country from Telegram User ID</p>
                    </div>
                </div>
                <span class="px-3 py-1.5 bg-green-100 text-green-700 text-xs font-bold rounded-full">GET</span>
            </div>
            
            <div class="bg-gray-900 rounded-lg p-3 mb-3 overflow-x-auto">
                <code class="text-green-400 text-sm">/api/tg?userid=7577849048</code>
            </div>
            
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 mb-4">
                <div class="bg-gray-50 rounded-lg p-3">
                    <p class="text-xs font-semibold text-gray-700 mb-1">Query Parameter</p>
                    <code class="text-xs text-cyan-600">userid</code>
                    <p class="text-xs text-gray-500 mt-1">Numeric Telegram User ID (e.g., 7577849048)</p>
                </div>
                <div class="bg-gray-50 rounded-lg p-3">
                    <p class="text-xs font-semibold text-gray-700 mb-1">Example</p>
                    <code class="text-xs text-cyan-600">/api/tg?userid=7577849048</code>
                </div>
            </div>
            
            <!-- Code Examples -->
            <div class="mt-4 border-t pt-4">
                <p class="text-sm font-semibold mb-3">💻 Code Examples:</p>
                <div class="flex gap-1 md:gap-2 mb-3 flex-wrap">
                    <button onclick="showCode(this, 'code-python')" class="tab-btn active px-3 py-1.5 text-xs rounded-lg bg-gray-200 font-medium">🐍 Python</button>
                    <button onclick="showCode(this, 'code-java')" class="tab-btn px-3 py-1.5 text-xs rounded-lg bg-gray-200 font-medium">☕ Java</button>
                    <button onclick="showCode(this, 'code-cpp')" class="tab-btn px-3 py-1.5 text-xs rounded-lg bg-gray-200 font-medium">⚡ C++</button>
                    <button onclick="showCode(this, 'code-php')" class="tab-btn px-3 py-1.5 text-xs rounded-lg bg-gray-200 font-medium">🐘 PHP</button>
                    <button onclick="showCode(this, 'code-js')" class="tab-btn px-3 py-1.5 text-xs rounded-lg bg-gray-200 font-medium">📜 JavaScript</button>
                </div>
                
                <div id="code-python" class="code-block">
                    <pre class="language-python"><code>import requests

user_id = "7577849048"
url = f"https://api.example.com/api/tg?userid={user_id}"

response = requests.get(url)
data = response.json()

if data.get("success"):
    print(f"📱 Phone: {data['phone_number']}")
    print(f"🌍 Country: {data['country']}")
    print(f"📞 Code: {data['country_code']}")
    print(f"⚡ Response: {data['response_time']}")
else:
    print(f"❌ Error: {data['error']}")</code></pre>
                </div>
                
                <div id="code-java" class="code-block hidden">
                    <pre class="language-java"><code>import java.net.http.*;
import java.net.URI;

public class TGLookup {
    public static void main(String[] args) throws Exception {
        String userId = "7577849048";
        HttpClient client = HttpClient.newHttpClient();
        HttpRequest request = HttpRequest.newBuilder()
            .uri(URI.create("https://api.example.com/api/tg?userid=" + userId))
            .GET()
            .build();
        
        client.sendAsync(request, HttpResponse.BodyHandlers.ofString())
            .thenApply(HttpResponse::body)
            .thenAccept(System.out::println)
            .join();
    }
}</code></pre>
                </div>
                
                <div id="code-cpp" class="code-block hidden">
                    <pre class="language-cpp"><code>#include &lt;iostream&gt;
#include &lt;curl/curl.h&gt;
#include &lt;nlohmann/json.hpp&gt;

using json = nlohmann::json;

size_t WriteCallback(void* contents, size_t size, size_t nmemb, std::string* output) {
    output->append((char*)contents, size * nmemb);
    return size * nmemb;
}

int main() {
    std::string userId = "7577849048";
    std::string url = "https://api.example.com/api/tg?userid=" + userId;
    
    CURL* curl = curl_easy_init();
    std::string response;
    
    if(curl) {
        curl_easy_setopt(curl, CURLOPT_URL, url.c_str());
        curl_easy_setopt(curl, CURLOPT_WRITEFUNCTION, WriteCallback);
        curl_easy_setopt(curl, CURLOPT_WRITEDATA, &response);
        curl_easy_perform(curl);
        curl_easy_cleanup(curl);
        
        json data = json::parse(response);
        std::cout << "Phone: " << data["phone_number"] << std::endl;
        std::cout << "Country: " << data["country"] << std::endl;
    }
    return 0;
}</code></pre>
                </div>
                
                <div id="code-php" class="code-block hidden">
                    <pre class="language-php"><code>&lt;?php
$userId = "7577849048";
$url = "https://api.example.com/api/tg?userid=" . $userId;

$ch = curl_init();
curl_setopt($ch, CURLOPT_URL, $url);
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
$response = curl_exec($ch);
curl_close($ch);

$data = json_decode($response, true);

if ($data['success']) {
    echo "📱 Phone: " . $data['phone_number'] . "\n";
    echo "🌍 Country: " . $data['country'] . "\n";
    echo "📞 Code: " . $data['country_code'] . "\n";
} else {
    echo "❌ Error: " . $data['error'] . "\n";
}
?&gt;</code></pre>
                </div>
                
                <div id="code-js" class="code-block hidden">
                    <pre class="language-javascript"><code>const userId = "7577849048";
const url = `https://api.example.com/api/tg?userid=${userId}`;

// Using fetch
fetch(url)
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            console.log(`📱 Phone: ${data.phone_number}`);
            console.log(`🌍 Country: ${data.country}`);
            console.log(`📞 Code: ${data.country_code}`);
        }
    })
    .catch(err => console.error('Error:', err));

// Using async/await
async function resolveTG(userId) {
    const response = await fetch(
        `https://api.example.com/api/tg?userid=${userId}`
    );
    return await response.json();
}</code></pre>
                </div>
            </div>
        </div>
        
        <!-- Response Fields -->
        <div class="bg-white rounded-2xl p-4 md:p-6 shadow-lg mb-4 md:mb-6">
            <h3 class="text-lg md:text-xl font-bold text-gray-900 mb-4">📋 Response Fields</h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-2">
                <div class="flex items-start gap-2 p-2 hover:bg-gray-50 rounded-lg"><span class="font-mono text-xs bg-gray-100 px-2 py-1 rounded">telegram_userid</span><span class="text-sm text-gray-600">Input User ID</span></div>
                <div class="flex items-start gap-2 p-2 hover:bg-gray-50 rounded-lg"><span class="font-mono text-xs bg-gray-100 px-2 py-1 rounded">phone_number</span><span class="text-sm text-gray-600">Phone number (+91)</span></div>
                <div class="flex items-start gap-2 p-2 hover:bg-gray-50 rounded-lg"><span class="font-mono text-xs bg-gray-100 px-2 py-1 rounded">country</span><span class="text-sm text-gray-600">Country name</span></div>
                <div class="flex items-start gap-2 p-2 hover:bg-gray-50 rounded-lg"><span class="font-mono text-xs bg-gray-100 px-2 py-1 rounded">country_code</span><span class="text-sm text-gray-600">Country dial code</span></div>
                <div class="flex items-start gap-2 p-2 hover:bg-gray-50 rounded-lg"><span class="font-mono text-xs bg-gray-100 px-2 py-1 rounded">response_time</span><span class="text-sm text-gray-600">API response time</span></div>
                <div class="flex items-start gap-2 p-2 hover:bg-gray-50 rounded-lg"><span class="font-mono text-xs bg-gray-100 px-2 py-1 rounded">checked_at</span><span class="text-sm text-gray-600">Lookup timestamp</span></div>
            </div>
        </div>
        
        <!-- Sample Response -->
        <div class="bg-gray-900 rounded-2xl p-4 md:p-6">
            <h3 class="text-lg md:text-xl font-bold text-white mb-4 flex items-center gap-2">
                <i class="ri-code-box-line text-cyan-400"></i> Sample Response
            </h3>
            <pre class="text-green-400 text-xs overflow-x-auto">{
  "success": true,
  "telegram_userid": "7577849048",
  "phone_number": "7817882569",
  "country": "India",
  "country_code": "+91",
  "response_time": "0.56s",
  "checked_at": "2026-04-24 17:30:45 UTC",
  "api_info": {
    "developed_by": "Creator Shyamchand & Ayan",
    "organization": "CEO & Founder Of - Nexxon Hackers",
    "version": "1.0.0"
  }
}</pre>
        </div>
    </section>

    <!-- Developer Credit -->
    <div class="text-center py-6 md:py-8">
        <div class="inline-block gradient-bg text-white px-6 md:px-10 py-4 md:py-5 rounded-2xl md:rounded-3xl shadow-xl">
            <p class="font-bold text-lg md:text-2xl">Developed by Creator Shyamchand & Ayan</p>
            <p class="text-sm md:text-lg opacity-95">CEO & Founder Of - Nexxon Hackers</p>
        </div>
        <p class="text-xs md:text-sm text-gray-500 mt-3">Powered by OpenOSINT • For Educational Purposes Only</p>
    </div>

</main>

<script>
function showCode(btn, id) {
    const parent = btn.parentElement.parentElement;
    parent.querySelectorAll('.code-block').forEach(b => b.classList.add('hidden'));
    parent.querySelectorAll('.tab-btn').forEach(b => {
        b.classList.remove('active', '!bg-cyan-600', 'text-white');
        b.classList.add('bg-gray-200');
    });
    document.getElementById(id).classList.remove('hidden');
    btn.classList.add('active', '!bg-cyan-600', 'text-white');
    btn.classList.remove('bg-gray-200');
}
document.querySelectorAll('.tab-btn.active').forEach(btn => {
    btn.classList.add('!bg-cyan-600', 'text-white');
    btn.classList.remove('bg-gray-200');
});

function syntaxHighlight(json) {
    json = json.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
    return json.replace(/("(\\u[a-zA-Z0-9]{4}|\\[^u]|[^\\"])*"(\\s*:)?|\\b(true|false|null)\\b|-?\\d+(?:\\.\\d*)?(?:[eE][+\\-]?\\d+)?)/g, function(m) {
        let cls = 'json-number';
        if (/^"/.test(m)) cls = m.includes(':') ? 'json-key' : 'json-string';
        else if (/true|false/.test(m)) cls = 'json-boolean';
        else if (/null/.test(m)) cls = 'json-null';
        return '<span class="' + cls + '">' + m + '</span>';
    });
}

async function fetchTG() {
    const userId = document.getElementById('useridInput').value.trim();
    if (!userId) { alert('Please enter a Telegram User ID'); return; }
    
    const responseContainer = document.getElementById('responseContainer');
    const responseTime = document.getElementById('responseTime');
    const loadingIndicator = document.getElementById('loadingIndicator');
    const errorDisplay = document.getElementById('errorDisplay');
    
    responseContainer.classList.add('hidden');
    errorDisplay.classList.add('hidden');
    loadingIndicator.classList.remove('hidden');
    
    const startTime = Date.now();
    
    try {
        const response = await fetch('/api/tg?userid=' + encodeURIComponent(userId));
        const data = await response.json();
        const elapsed = Date.now() - startTime;
        
        loadingIndicator.classList.add('hidden');
        responseTime.textContent = `(${elapsed}ms)`;
        
        const jsonStr = JSON.stringify(data, null, 2);
        document.getElementById('responseDisplay').innerHTML = syntaxHighlight(jsonStr);
        responseContainer.classList.remove('hidden');
        
    } catch (error) {
        loadingIndicator.classList.add('hidden');
        document.getElementById('errorMessage').textContent = error.message;
        errorDisplay.classList.remove('hidden');
    }
}

document.getElementById('searchBtn').addEventListener('click', fetchTG);
document.getElementById('useridInput').addEventListener('keypress', (e) => { if (e.key === 'Enter') fetchTG(); });

document.getElementById('copyBtn').addEventListener('click', function() {
    const text = document.getElementById('responseDisplay').textContent;
    navigator.clipboard.writeText(text).then(() => {
        const btn = document.getElementById('copyBtn');
        btn.innerHTML = '<i class="ri-check-line"></i> Copied!';
        setTimeout(() => btn.innerHTML = '<i class="ri-file-copy-line"></i> Copy JSON', 2000);
    });
});
</script>
</body>
</html>
'''

# ---------------- TG API LOGIC ----------------
def resolve_telegram_user(user_id):
    """Fetch Telegram user info from backend API"""
    user_id = user_id.strip()
    
    if not user_id.isdigit():
        return {
            "success": False,
            "error": "Invalid User ID. Must be numeric only.",
            "telegram_userid": user_id
        }
    
    try:
        url = f"{API_BASE_URL}/@abhigyan_codes/userid={user_id}"
        response = requests.get(url, timeout=15)
        
        if response.status_code == 200:
            data = response.json()
            api_result = data.get("result", {})
            
            result = OrderedDict()
            result["success"] = api_result.get("success", True)
            result["telegram_userid"] = user_id
            result["phone_number"] = api_result.get("number", "N/A")
            result["country"] = api_result.get("country", "N/A")
            result["country_code"] = api_result.get("country_code", "N/A")
            result["response_time"] = api_result.get("response_time", "N/A")
            result["checked_at"] = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
            result["api_info"] = {
                "developed_by": "Creator Shyamchand & Ayan",
                "organization": "CEO & Founder Of - Nexxon Hackers",
                "version": "1.0.0"
            }
            
            return result
        else:
            return {
                "success": False,
                "error": "User ID not found or invalid",
                "telegram_userid": user_id
            }
            
    except requests.RequestException as e:
        return {
            "success": False,
            "error": f"Request failed: {str(e)}",
            "telegram_userid": user_id
        }

# ---------------- API ROUTES ----------------
@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route("/api/tg", methods=["GET"])
def api_tg():
    user_id = request.args.get("userid")
    
    if not user_id:
        return jsonify({
            "success": False,
            "error": "Please provide ?userid=USER_ID",
            "example": "/api/tg?userid=7577849048",
            "api_info": {
                "developed_by": "Creator Shyamchand & Ayan",
                "organization": "CEO & Founder Of - Nexxon Hackers"
            }
        }), 400
    
    result = resolve_telegram_user(user_id)
    
    status_code = 200 if result.get("success") else 400
    return app.response_class(
        response=json.dumps(result, ensure_ascii=False, indent=2),
        mimetype='application/json',
        status=status_code
    )

@app.route("/api/batch", methods=["POST"])
def api_batch():
    try:
        data = request.get_json()
        
        if not data or "userids" not in data:
            return jsonify({
                "success": False,
                "error": "Please provide JSON with 'userids' array",
                "example": {"userids": ["7577849048", "1234567890"]}
            }), 400
        
        user_ids = data["userids"][:10]
        results = []
        
        for uid in user_ids:
            results.append(resolve_telegram_user(uid))
        
        return jsonify({
            "success": True,
            "total_requested": len(user_ids),
            "total_resolved": sum(1 for r in results if r.get("success")),
            "results": results,
            "checked_at": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC"),
            "api_info": {
                "developed_by": "Creator Shyamchand & Ayan",
                "organization": "CEO & Founder Of - Nexxon Hackers"
            }
        })
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.errorhandler(404)
def not_found(e):
    return jsonify({
        "success": False,
        "error": "Endpoint not found. Use /api/tg?userid=USER_ID",
        "available_endpoints": ["/", "/api/tg?userid=USER_ID", "/api/batch"],
        "api_info": {
            "developed_by": "Creator Shyamchand & Ayan",
            "organization": "CEO & Founder Of - Nexxon Hackers"
        }
    }), 404

# ---------------- MAIN ----------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
