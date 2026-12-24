

# Session- 18

Que 1.
<p>Create 'recharge_regex.ipynb' that writes 'recharge_sms.txt' with 10 fictional SMS lines like 'Recharge of Rs.299 for 9000000001 done on 14/03/2026. Support: help@fastnet-example.com'. Use invented numbers from 9000000001 to 9000000010, 4 different example-style emails and amounts from Rs.19 to Rs.999. Read the file back and use re.findall() to extract all 10-digit mobile numbers and all emails, printing both lists and their counts.</p>

![alt text](image-57.png)

Que 2.
<p>In 'recharge_regex.ipynb', use re.search() with groups to print the first DD/MM/YYYY date with .group(), and re.findall() on r'Rs\.(\d+)' to get every amount. Convert the amounts with int() and print the total recharged and the largest recharge. Hint: The dot in 'Rs.' must be escaped as \. in the pattern, or it matches any character.</p>

![alt text](image-58.png)

Que 3.
<p>Use re.sub() to write 'recharge_sms_clean.txt' where each mobile number is masked as XXXXXXX001 style (last three digits kept) and each date is rewritten from DD/MM/YYYY to YYYY-MM-DD with backreferences. Print the first 3 cleaned lines. Hint: re.sub(r'(\d{2})/(\d{2})/(\d{4})', r'\3-\2-\1', text) swaps the date parts.</p>

![alt text](image-59.png)

Que 4.
<p>Finish with validate_contact(text) using re.fullmatch() that returns 'email', 'mobile' (10 digits starting 6 to 9) or 'invalid'. Test 'help@fastnet-example.com', 'a.b@site.in', '9000000001', '5000000001', 'name@@x.com', '90000', 'info@host' and 'user_1@example.org'. Expected: email, email, mobile, invalid, invalid, invalid, invalid, email. Save one result per line to 'regex_validation.txt' and submit.</p>

![alt text](image-60.png)