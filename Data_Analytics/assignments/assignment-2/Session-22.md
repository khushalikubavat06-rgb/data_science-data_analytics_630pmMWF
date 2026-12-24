
# Session-22

Que 1.
<p>Create 'api_advanced.ipynb' with a requests.Session() and set session.headers.update({'X-Student': <your name>}). Call 'https://httpbin.org/cookies/set?course=data_science', then 'https://httpbin.org/headers' and 'https://httpbin.org/cookies' with the same session. Print the headers and cookies the server reports, proving both persisted across calls. Hint: httpbin redirects after setting a cookie, and Session follows redirects and stores the cookie automatically.</p>

![alt text](image-70.png)

![alt text](image-71.png)

Que 2.
<p>Build 'auth_report.json' from five httpbin calls: an API key sent in the header X-API-Key to /headers, the same key as query parameter api_key to /get, a Bearer token (headers={'Authorization': 'Bearer test_token_123'}) to /bearer, basic auth with auth=('student', 'pass123') to /basic-auth/student/pass123, and /bearer without the header (it returns 401). Record call name, status and a one-line result for each.</p>

![alt text](image-72.png)

![alt text](image-73.png)

![alt text](image-74.png)

Que 3.
<p>Compare sequential and concurrent calls with asyncio: define async def fake_api_call(i) that awaits asyncio.sleep(1) and returns i, run 5 calls one after another, then again with asyncio.gather(), and print both timings from time.perf_counter() (about 5 s and about 1 s). Hint: In Jupyter use await main() directly, because asyncio.run() fails when a loop is already running. Constraint: Do not install aiohttp or any other package.</p>

![alt text](image-75.png)

Que 4.
<p>Finish with a simulated OAuth flow in 'fake_oauth.py': token_endpoint(client_id, client_secret) returns {'access_token': 'tok_' plus str(time.time()), 'token_type': 'Bearer', 'expires_in': 3} for 'demo_app' and 'demo_secret', else raises PermissionError. Write get_profile() that refreshes the token automatically once time.time() passes expiry. Call it, wait 4 seconds, call again, and write each token request to 'oauth_flow.log' (exactly 2 lines). Constraint: Keep it local; do not register with any real OAuth provider.</p>

![alt text](image-76.png)

