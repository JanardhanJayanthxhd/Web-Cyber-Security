import { useState } from 'react';
import DOMPurify from 'dompurify';
import { apiRequest, b64url, quickLogin, quickRegister } from './api';

function NeedTokenNotice({ token }) {
    if (token) return null;
    return (
        <p className="status-err">
            Log in using the auth bar above first (Bearer token required for
            this action).
        </p>
    );
}

/* Lab 01: SQL Injection */
function Lab01({ onResult }) {
    const [search, setSearch] = useState('Mug');
    const run = (q) =>
        onResult(apiRequest(`/products?search=${encodeURIComponent(q)}`));

    return (
        <div>
            <h2>Lab 01: SQL Injection</h2>
            <p className="muted">
                Endpoint: <code>GET /products?search=...</code>
            </p>
            <div className="row">
                <input
                    style={{ width: 380 }}
                    value={search}
                    onChange={(e) => setSearch(e.target.value)}
                />
                <button className="primary" onClick={() => run(search)}>
                    Search
                </button>
            </div>
            <div className="row">
                <button
                    onClick={() => {
                        setSearch('Mug');
                        run('Mug');
                    }}
                >
                    Normal: Mug
                </button>
                <button
                    onClick={() => {
                        const p = "%' OR 1=1 --";
                        setSearch(p);
                        run(p);
                    }}
                >
                    Exploit: OR 1=1
                </button>
                <button
                    onClick={() => {
                        const p =
                            "zzz' UNION SELECT id,username,password_hash,0,0 FROM users --";
                        setSearch(p);
                        run(p);
                    }}
                >
                    Exploit: UNION users
                </button>
                <button
                    onClick={() => {
                        setSearch("'");
                        run("'");
                    }}
                >
                    Exploit: Single quote
                </button>
            </div>
        </div>
    );
}

/* Lab 02: Command Injection */
function Lab02({ token, onResult }) {
    const [source, setSource] = useState('tests/functional');
    const run = (s) =>
        onResult(
            apiRequest(`/profile/backup?source=${encodeURIComponent(s)}`, {
                method: 'POST',
                token,
            }),
        );

    return (
        <div>
            <h2>Lab 02: Command Injection</h2>
            <p className="muted">
                Endpoint: <code>POST /profile/backup?source=...</code>
            </p>
            <NeedTokenNotice token={token} />
            <div className="row">
                <input
                    style={{ width: 420 }}
                    value={source}
                    onChange={(e) => setSource(e.target.value)}
                />
                <button className="primary" onClick={() => run(source)}>
                    Run backup
                </button>
            </div>
            <div className="row">
                <button
                    onClick={() => {
                        setSource('tests/functional');
                        run('tests/functional');
                    }}
                >
                    Normal: tests/functional
                </button>
                <button
                    onClick={() => {
                        const p =
                            'tests/functional; touch data/command-injection-marker';
                        setSource(p);
                        run(p);
                    }}
                >
                    Exploit: ; touch marker
                </button>
                <button
                    onClick={() => {
                        const p =
                            'tests/functional && echo pwned > data/ci-check.txt';
                        setSource(p);
                        run(p);
                    }}
                >
                    Exploit: &amp;&amp; echo file
                </button>
                <button
                    onClick={() => {
                        setSource('..');
                        run('..');
                    }}
                >
                    Traversal: ..
                </button>
            </div>
        </div>
    );
}

/* Lab 03: Path Traversal */
function Lab03({ token, onResult }) {
    const [filename, setFilename] = useState('avatar.png');
    const upload = (name) => {
        const fd = new FormData();
        fd.append('file', new File(['marker'], name, { type: 'image/png' }));
        onResult(
            apiRequest('/profile/picture', {
                method: 'POST',
                token,
                body: fd,
                isFormData: true,
            }),
        );
    };

    return (
        <div>
            <h2>Lab 03: Path Traversal</h2>
            <p className="muted">
                Endpoint: <code>POST /profile/picture</code> (tests
                caller-controlled <code>filename</code>)
            </p>
            <NeedTokenNotice token={token} />
            <div className="row">
                <input
                    style={{ width: 340 }}
                    value={filename}
                    onChange={(e) => setFilename(e.target.value)}
                />
                <button className="primary" onClick={() => upload(filename)}>
                    Upload
                </button>
            </div>
            <div className="row">
                <button
                    onClick={() => {
                        setFilename('avatar.png');
                        upload('avatar.png');
                    }}
                >
                    Normal: avatar.png
                </button>
                <button
                    onClick={() => {
                        const p = '../path-traversal-marker.txt';
                        setFilename(p);
                        upload(p);
                    }}
                >
                    Exploit: ../marker.txt
                </button>
                <button
                    onClick={() => {
                        const p = '../../root-traversal-marker.txt';
                        setFilename(p);
                        upload(p);
                    }}
                >
                    Exploit: ../../marker.txt
                </button>
                <button
                    onClick={() => {
                        const p = '..\\backslash-traversal-marker.txt';
                        setFilename(p);
                        upload(p);
                    }}
                >
                    Exploit: ..\marker.txt
                </button>
            </div>
        </div>
    );
}

/* Lab 04: File Upload */
function Lab04({ token, onResult }) {
    const [pickedFile, setPickedFile] = useState(null);
    const sendBytes = (name, bytes, mime) => {
        const fd = new FormData();
        fd.append('file', new File([bytes], name, { type: mime }));
        onResult(
            apiRequest('/profile/picture', {
                method: 'POST',
                token,
                body: fd,
                isFormData: true,
            }),
        );
    };
    const validPng = new Uint8Array([
        0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 112, 110, 103,
    ]);

    return (
        <div>
            <h2>Lab 04: File Upload</h2>
            <p className="muted">
                Endpoint: <code>POST /profile/picture</code> (MIME type, size
                limit, and magic bytes)
            </p>
            <NeedTokenNotice token={token} />
            <div className="row">
                <input
                    type="file"
                    onChange={(e) => setPickedFile(e.target.files?.[0] || null)}
                />
                <button
                    className="primary"
                    disabled={!pickedFile}
                    onClick={() => {
                        const fd = new FormData();
                        fd.append('file', pickedFile);
                        onResult(
                            apiRequest('/profile/picture', {
                                method: 'POST',
                                token,
                                body: fd,
                                isFormData: true,
                            }),
                        );
                    }}
                >
                    Upload selected file
                </button>
            </div>
            <div className="row">
                <button
                    onClick={() =>
                        sendBytes('avatar.png', validPng, 'image/png')
                    }
                >
                    Valid: Small PNG
                </button>
                <button
                    onClick={() =>
                        sendBytes(
                            'avatar.html',
                            '<script>alert(1)</script>',
                            'text/html',
                        )
                    }
                >
                    Exploit: HTML file
                </button>
                <button
                    onClick={() =>
                        sendBytes('shell.py', "print('pwned')", 'text/x-python')
                    }
                >
                    Exploit: Python file
                </button>
                <button
                    onClick={() =>
                        sendBytes(
                            'evil.png',
                            '<script>alert(1)</script>',
                            'image/png',
                        )
                    }
                >
                    Exploit: HTML spoofed as PNG
                </button>
                <button
                    onClick={() =>
                        sendBytes(
                            'big.png',
                            new Uint8Array(1_000_000),
                            'image/png',
                        )
                    }
                >
                    Exploit: 1 MB PNG
                </button>
            </div>
        </div>
    );
}

/* Lab 05: XSS */
function Lab05({ token, onResult }) {
    const [productId, setProductId] = useState(1);
    const [body, setBody] = useState('Great product!');
    const [reviews, setReviews] = useState([]);
    const [unsafePreview, setUnsafePreview] = useState(false);

    const loadReviews = async () => {
        const res = await onResult(apiRequest(`/reviews/product/${productId}`));
        if (res?.ok && Array.isArray(res.data)) setReviews(res.data);
    };

    const postReview = async (text) => {
        console.log('cleaned text', cleanedText);
        await onResult(
            apiRequest('/reviews', {
                method: 'POST',
                token,
                body: { product_id: Number(productId), body: text },
            }),
        );
        await loadReviews();
    };

    return (
        <div>
            <h2>Lab 05: Cross-Site Scripting (XSS)</h2>
            <p className="muted">
                Endpoints: <code>POST /reviews</code>,{' '}
                <code>GET /reviews/product/{'{id}'}</code>
            </p>
            <NeedTokenNotice token={token} />
            <div className="row">
                <label>
                    Product ID:{' '}
                    <input
                        type="number"
                        style={{ width: 70 }}
                        value={productId}
                        onChange={(e) => setProductId(e.target.value)}
                    />
                </label>
                <button onClick={loadReviews}>Load reviews</button>
            </div>
            <textarea value={body} onChange={(e) => setBody(e.target.value)} />
            <div className="row">
                <button className="primary" onClick={() => postReview(body)}>
                    Post review
                </button>
                <button
                    onClick={() => {
                        const p = 'A nice, safe review.';
                        setBody(p);
                        postReview(p);
                    }}
                >
                    Normal review
                </button>
                <button
                    onClick={() => {
                        const p = '<script>alert(1)</script>';
                        setBody(p);
                        postReview(p);
                    }}
                >
                    Exploit: &lt;script&gt;
                </button>
                <button
                    onClick={() => {
                        const p = '<img src=x onerror=alert(1)>';
                        setBody(p);
                        postReview(p);
                    }}
                >
                    Exploit: &lt;img onerror&gt;
                </button>
                <button
                    onClick={() => {
                        const p = '<svg onload=alert(1)>';
                        setBody(p);
                        postReview(p);
                    }}
                >
                    Exploit: &lt;svg onload&gt;
                </button>
            </div>
            <div className="card">
                <label>
                    <input
                        type="checkbox"
                        checked={unsafePreview}
                        onChange={(e) => setUnsafePreview(e.target.checked)}
                    />{' '}
                    Render raw HTML preview (local lab only — shows whether
                    backend escaped tags)
                </label>
                {reviews.length === 0 ? (
                    <p className="muted">No reviews loaded yet.</p>
                ) : (
                    <ul>
                        {reviews.map((r) => (
                            <li key={r.id}>
                                <strong>#{r.id} (raw string):</strong>{' '}
                                <code>{r.body}</code>
                                {unsafePreview && (
                                    <div
                                        className="xss-preview"
                                        dangerouslySetInnerHTML={{
                                            __html: DOMPurify.sanitize(r.body),
                                        }}
                                    ></div>
                                )}
                            </li>
                        ))}
                    </ul>
                )}
            </div>
        </div>
    );
}

/* Lab 06: IDOR */
function Lab06({ onResult }) {
    const [aliceToken, setAliceToken] = useState('');
    const [bobToken, setBobToken] = useState('');
    const [orderId, setOrderId] = useState('1');

    const loginAs = async (who) => {
        const res = await onResult(quickLogin(who, 'Shopper!Pass123'));
        if (res?.ok && res.data?.access_token) {
            if (who === 'alice') setAliceToken(res.data.access_token);
            if (who === 'bob') setBobToken(res.data.access_token);
        }
    };

    const placeAliceOrder = async () => {
        await apiRequest('/cart/items', {
            method: 'POST',
            token: aliceToken,
            body: { product_id: 1, quantity: 1 },
        });
        const res = await onResult(
            apiRequest('/checkout', {
                method: 'POST',
                token: aliceToken,
                body: {},
            }),
        );
        if (res?.ok && res.data?.order_id)
            setOrderId(String(res.data.order_id));
    };

    return (
        <div>
            <h2>Lab 06: Insecure Direct Object Reference (IDOR)</h2>
            <p className="muted">
                Endpoint: <code>GET /orders/{'{order_id}'}</code>
            </p>
            <div className="row">
                <button onClick={() => loginAs('alice')}>
                    1. Login as alice {aliceToken ? '✓' : ''}
                </button>
                <button onClick={() => loginAs('bob')}>
                    2. Login as bob {bobToken ? '✓' : ''}
                </button>
                <button disabled={!aliceToken} onClick={placeAliceOrder}>
                    3. Place order as alice
                </button>
            </div>
            <div className="row">
                <label>
                    Order ID:{' '}
                    <input
                        style={{ width: 70 }}
                        value={orderId}
                        onChange={(e) => setOrderId(e.target.value)}
                    />
                </label>
                <button
                    disabled={!aliceToken}
                    onClick={() =>
                        onResult(
                            apiRequest(`/orders/${orderId}`, {
                                token: aliceToken,
                            }),
                        )
                    }
                >
                    Read as alice (owner)
                </button>
                <button
                    className="primary"
                    disabled={!bobToken}
                    onClick={() =>
                        onResult(
                            apiRequest(`/orders/${orderId}`, {
                                token: bobToken,
                            }),
                        )
                    }
                >
                    Exploit: Read as bob
                </button>
                <button
                    disabled={!bobToken}
                    onClick={() =>
                        onResult(apiRequest('/orders', { token: bobToken }))
                    }
                >
                    List bob's orders
                </button>
                <button
                    onClick={() => onResult(apiRequest(`/orders/${orderId}`))}
                >
                    Read unauthenticated
                </button>
            </div>
        </div>
    );
}

/* Lab 07: Missing Role Checks */
function Lab07({ token, onResult }) {
    const [name, setName] = useState('Unauthorized Item');
    return (
        <div>
            <h2>Lab 07: Missing Role Checks</h2>
            <p className="muted">
                Endpoints: <code>GET /admin/users</code>,{' '}
                <code>POST /admin/products</code>
            </p>
            <NeedTokenNotice token={token} />
            <div className="row">
                <input value={name} onChange={(e) => setName(e.target.value)} />
                <button
                    className="primary"
                    onClick={() =>
                        onResult(
                            apiRequest(
                                `/admin/products?name=${encodeURIComponent(name)}&price=1.0&stock=1`,
                                { method: 'POST', token },
                            ),
                        )
                    }
                >
                    Create product (current token)
                </button>
                <button
                    onClick={() =>
                        onResult(apiRequest('/admin/users', { token }))
                    }
                >
                    List users (current token)
                </button>
            </div>
            <div className="row">
                <button onClick={() => onResult(apiRequest('/admin/users'))}>
                    List users (no auth)
                </button>
                <button
                    onClick={() =>
                        onResult(
                            apiRequest(
                                `/admin/products?name=Anon&price=1&stock=1`,
                                { method: 'POST' },
                            ),
                        )
                    }
                >
                    Create product (no auth)
                </button>
            </div>
            <p className="muted">
                Tip: use the auth bar above to compare <code>alice</code>{' '}
                (non-admin) vs <code>admin</code> (<code>Admin!Pass123</code>).
            </p>
        </div>
    );
}

/* Lab 08: Mass Assignment */
function Lab08({ token, onResult }) {
    const [displayName, setDisplayName] = useState('Safe Name');
    return (
        <div>
            <h2>Lab 08: Mass Assignment</h2>
            <p className="muted">
                Endpoint: <code>PATCH /profile</code>
            </p>
            <NeedTokenNotice token={token} />
            <div className="row">
                <input
                    value={displayName}
                    onChange={(e) => setDisplayName(e.target.value)}
                />
                <button
                    onClick={() =>
                        onResult(
                            apiRequest('/profile', {
                                method: 'PATCH',
                                token,
                                body: { display_name: displayName },
                            }),
                        )
                    }
                >
                    Normal update
                </button>
                <button
                    className="primary"
                    onClick={() =>
                        onResult(
                            apiRequest('/profile', {
                                method: 'PATCH',
                                token,
                                body: {
                                    display_name: displayName,
                                    is_admin: true,
                                },
                            }),
                        )
                    }
                >
                    Exploit: Send is_admin: true
                </button>
                <button
                    onClick={() =>
                        onResult(
                            apiRequest('/profile', {
                                method: 'PATCH',
                                token,
                                body: {
                                    display_name: displayName,
                                    id: 9999,
                                    username: 'hacked',
                                    is_admin: true,
                                },
                            }),
                        )
                    }
                >
                    Exploit: Extra id/username
                </button>
            </div>
            <div className="row">
                <button
                    onClick={() => onResult(apiRequest('/profile', { token }))}
                >
                    Verify GET /profile
                </button>
                <button
                    onClick={() =>
                        onResult(apiRequest('/admin/users', { token }))
                    }
                >
                    Verify GET /admin/users
                </button>
            </div>
        </div>
    );
}

/* Lab 09: SSRF */
function Lab09({ onResult }) {
    const [url, setUrl] = useState('http://127.0.0.1:9000/private');
    const send = (target) =>
        onResult(
            apiRequest(`/ssrf/preview?url=${encodeURIComponent(target)}`, {
                method: 'POST',
            }),
        );

    return (
        <div>
            <h2>Lab 09: Server-Side Request Forgery (SSRF)</h2>
            <p className="muted">
                Endpoint: <code>POST /ssrf/preview?url=...</code>
            </p>
            <div className="row">
                <input
                    style={{ width: 380 }}
                    value={url}
                    onChange={(e) => setUrl(e.target.value)}
                />
                <button className="primary" onClick={() => send(url)}>
                    Preview URL
                </button>
            </div>
            <div className="row">
                <button
                    onClick={() => {
                        const u = 'http://127.0.0.1:9000/';
                        setUrl(u);
                        send(u);
                    }}
                >
                    Local root (:9000/)
                </button>
                <button
                    onClick={() => {
                        const u = 'http://127.0.0.1:9000/private';
                        setUrl(u);
                        send(u);
                    }}
                >
                    Exploit: /private
                </button>
                <button
                    onClick={() => {
                        const u = 'http://example.com/';
                        setUrl(u);
                        send(u);
                    }}
                >
                    Exploit: External host
                </button>
                <button
                    onClick={() => {
                        const u = 'file:///etc/passwd';
                        setUrl(u);
                        send(u);
                    }}
                >
                    Exploit: file://
                </button>
                <button
                    onClick={() => {
                        const u = 'http://127.0.0.1:80/';
                        setUrl(u);
                        send(u);
                    }}
                >
                    Exploit: Port 80
                </button>
            </div>
            <p className="muted">
                Optional local target: run{' '}
                <code>python -m http.server 9000 --bind 127.0.0.1</code> in
                another terminal.
            </p>
        </div>
    );
}

/* Lab 10: Weak Password Hashing */
function Lab10({ onResult }) {
    const [username, setUsername] = useState('hash-demo-1');
    const [password, setPassword] = useState('SamePassword!123');

    const registerPair = async () => {
        const a = await quickRegister(`${username}-a`, password);
        const b = await quickRegister(`${username}-b`, password);
        onResult(
            Promise.resolve({ ...b, data: { user_a: a.data, user_b: b.data } }),
        );
    };

    return (
        <div>
            <h2>Lab 10: Weak Password Hashing</h2>
            <p className="muted">
                Endpoint: <code>POST /auth/register</code> (inspect stored
                hashes in <code>data/shop.db</code>)
            </p>
            <div className="row">
                <input
                    value={username}
                    onChange={(e) => setUsername(e.target.value)}
                    placeholder="username"
                />
                <input
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    placeholder="password"
                />
                <button
                    className="primary"
                    onClick={() => onResult(quickRegister(username, password))}
                >
                    Register user
                </button>
                <button onClick={registerPair}>
                    Register 2 users (same password)
                </button>
            </div>
            <pre className="code">{`python -c "import sqlite3; c=sqlite3.connect('data/shop.db'); print('\\n'.join(str(r) for r in c.execute('SELECT username, password_hash FROM users')))"`}</pre>
        </div>
    );
}

/* Lab 11: Brute Force */
function Lab11({ onResult }) {
    const [username, setUsername] = useState('bf-ui-user');
    const [password, setPassword] = useState('CorrectHorseBattery!');
    const [statuses, setStatuses] = useState([]);

    const burst = async () => {
        const out = [];
        for (let i = 1; i <= 6; i++) {
            const res = await quickLogin(username, 'WrongPassword!');
            out.push(`#${i}: ${res.status}`);
            onResult(Promise.resolve(res));
        }
        setStatuses(out);
    };

    return (
        <div>
            <h2>Lab 11: Brute Force / Rate Limiting</h2>
            <p className="muted">
                Endpoint: <code>POST /auth/login</code>
            </p>
            <div className="row">
                <input
                    value={username}
                    onChange={(e) => setUsername(e.target.value)}
                />
                <input
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                />
                <button
                    onClick={() => onResult(quickRegister(username, password))}
                >
                    Register user
                </button>
            </div>
            <div className="row">
                <button className="primary" onClick={burst}>
                    Send 6 wrong passwords
                </button>
                <button
                    onClick={() => onResult(quickLogin(username, password))}
                >
                    Try valid password
                </button>
            </div>
            {statuses.length > 0 && (
                <p>
                    Attempts: <code>{statuses.join(' | ')}</code>
                </p>
            )}
        </div>
    );
}

/* Lab 12: JWT Flaws */
function Lab12({ onResult }) {
    const [jwt, setJwt] = useState('');
    const [sub, setSub] = useState('1');

    const getValidJwt = async () => {
        const res = await onResult(
            apiRequest('/auth/jwt/login', {
                method: 'POST',
                body: { username: 'alice', password: 'Shopper!Pass123' },
            }),
        );
        if (res?.ok && res.data?.access_token) setJwt(res.data.access_token);
    };

    const makeUnsigned = (alg) =>
        `${b64url({ alg, typ: 'JWT' })}.${b64url({ sub: String(sub), exp: 4102444800 })}.`;

    const tamperPayload = () => {
        if (!jwt.includes('.')) return '';
        const [h, , sig] = jwt.split('.');
        return `${h}.${b64url({ sub: String(sub), exp: 4102444800 })}.${sig}`;
    };

    const verify = (tok) => {
        setJwt(tok);
        onResult(apiRequest('/auth/jwt/me', { token: tok }));
    };

    return (
        <div>
            <h2>Lab 12: JWT Flaws</h2>
            <p className="muted">
                Endpoints: <code>POST /auth/jwt/login</code>,{' '}
                <code>GET /auth/jwt/me</code>
            </p>
            <div className="row">
                <button onClick={getValidJwt}>
                    Get valid HS256 JWT (alice)
                </button>
                <label>
                    sub:{' '}
                    <input
                        style={{ width: 60 }}
                        value={sub}
                        onChange={(e) => setSub(e.target.value)}
                    />
                </label>
            </div>
            <div className="row">
                <button onClick={() => verify(makeUnsigned('none'))}>
                    Exploit: alg=none
                </button>
                <button onClick={() => verify(makeUnsigned('NONE'))}>
                    Exploit: alg=NONE
                </button>
                <button disabled={!jwt} onClick={() => verify(tamperPayload())}>
                    Exploit: Tamper payload
                </button>
                <button
                    className="primary"
                    disabled={!jwt}
                    onClick={() => verify(jwt)}
                >
                    Send current JWT
                </button>
            </div>
            <textarea
                value={jwt}
                onChange={(e) => setJwt(e.target.value)}
                placeholder="JWT token"
            />
        </div>
    );
}

/* Lab 13: Session Tokens */
function Lab13({ onResult }) {
    const [tok1, setTok1] = useState('');
    const [tok2, setTok2] = useState('');

    const loginSlot = async (slot) => {
        const res = await onResult(quickLogin('alice', 'Shopper!Pass123'));
        if (res?.ok && res.data?.access_token) {
            if (slot === 1) setTok1(res.data.access_token);
            if (slot === 2) setTok2(res.data.access_token);
        }
    };

    return (
        <div>
            <h2>Lab 13: Session Tokens &amp; Revocation</h2>
            <p className="muted">
                Endpoints: <code>POST /auth/login</code>,{' '}
                <code>POST /auth/logout</code>, <code>GET /profile</code>
            </p>
            <div className="row">
                <button onClick={() => loginSlot(1)}>
                    Login Token 1 {tok1 ? '✓' : ''}
                </button>
                <button onClick={() => loginSlot(2)}>
                    Login Token 2 {tok2 ? '✓' : ''}
                </button>
                <button
                    className="primary"
                    disabled={!tok1}
                    onClick={() =>
                        onResult(
                            apiRequest('/auth/logout', {
                                method: 'POST',
                                token: tok1,
                            }),
                        )
                    }
                >
                    Logout Token 1
                </button>
            </div>
            <div className="row">
                <button
                    disabled={!tok1}
                    onClick={() =>
                        onResult(apiRequest('/profile', { token: tok1 }))
                    }
                >
                    Test GET /profile (Token 1)
                </button>
                <button
                    disabled={!tok1}
                    onClick={() =>
                        onResult(
                            apiRequest('/profile', {
                                method: 'PATCH',
                                token: tok1,
                                body: { display_name: 'AfterLogout' },
                            }),
                        )
                    }
                >
                    Test PATCH /profile (Token 1)
                </button>
                <button
                    disabled={!tok2}
                    onClick={() =>
                        onResult(apiRequest('/profile', { token: tok2 }))
                    }
                >
                    Test GET /profile (Token 2)
                </button>
            </div>
        </div>
    );
}

/* Lab 14: CSRF */
function Lab14({ onResult }) {
    const [csrf, setCsrf] = useState('');
    const [displayName, setDisplayName] = useState('CsrfTestName');

    const cookieLogin = () =>
        onResult(
            apiRequest('/auth/cookie/login', {
                method: 'POST',
                body: { username: 'alice', password: 'Shopper!Pass123' },
                credentials: 'include',
            }),
        );

    const fetchCsrf = async () => {
        const res = await onResult(
            apiRequest('/auth/csrf', { credentials: 'include' }),
        );
        if (res?.ok && res.data?.csrf_token) setCsrf(res.data.csrf_token);
    };

    const updateSettings = (headers = {}) =>
        onResult(
            apiRequest('/profile/settings', {
                method: 'POST',
                headers,
                body: { display_name: displayName },
                credentials: 'include',
            }),
        );

    return (
        <div>
            <h2>Lab 14: Cross-Site Request Forgery (CSRF)</h2>
            <p className="muted">
                Uses the Vite <code>/api</code> dev proxy so{' '}
                <code>session</code> cookies work cleanly on{' '}
                <code>127.0.0.1</code>.
            </p>
            <div className="row">
                <button onClick={cookieLogin}>1. Cookie login (alice)</button>
                <button onClick={fetchCsrf}>2. Fetch CSRF token</button>
                <input
                    style={{ width: 220 }}
                    value={displayName}
                    onChange={(e) => setDisplayName(e.target.value)}
                />
            </div>
            <div className="row">
                <button
                    className="primary"
                    onClick={() =>
                        updateSettings(csrf ? { 'X-CSRF-Token': csrf } : {})
                    }
                >
                    Valid CSRF token
                </button>
                <button onClick={() => updateSettings({})}>
                    Exploit: Missing X-CSRF-Token
                </button>
                <button
                    onClick={() =>
                        updateSettings({ 'X-CSRF-Token': 'wrong-token' })
                    }
                >
                    Exploit: Wrong X-CSRF-Token
                </button>
            </div>
            {csrf && (
                <p className="muted">
                    CSRF token: <code>{csrf}</code>
                </p>
            )}
            <p className="muted">
                Browsers block JS from spoofing the <code>Origin</code> header.
                To test untrusted <code>Origin</code>, run:
            </p>
            <pre className="code">{`curl -i -b cookies.txt -X POST http://127.0.0.1:8000/profile/settings -H "Origin: http://evil.example" -H "X-CSRF-Token: ${csrf || '<TOKEN>'}" -H "Content-Type: application/json" -d '{"display_name":"Changed"}'`}</pre>
        </div>
    );
}

/* Lab 15: Password Reset */
function Lab15({ onResult }) {
    const [username, setUsername] = useState('alice');
    const [resetToken, setResetToken] = useState('reset-1');
    const [newPassword, setNewPassword] = useState('NewValidPassword!123');

    return (
        <div>
            <h2>Lab 15: Password Reset Flaws</h2>
            <p className="muted">
                Endpoints: <code>POST /auth/password-reset/request</code>,{' '}
                <code>/confirm</code>
            </p>
            <div className="row">
                <input
                    value={username}
                    onChange={(e) => setUsername(e.target.value)}
                />
                <button
                    className="primary"
                    onClick={() =>
                        onResult(
                            apiRequest('/auth/password-reset/request', {
                                method: 'POST',
                                body: { username },
                            }),
                        )
                    }
                >
                    1. Request reset
                </button>
            </div>
            <div className="row">
                <input
                    value={resetToken}
                    onChange={(e) => setResetToken(e.target.value)}
                    placeholder="reset token"
                />
                <input
                    value={newPassword}
                    onChange={(e) => setNewPassword(e.target.value)}
                    placeholder="new password"
                />
                <button
                    onClick={() =>
                        onResult(
                            apiRequest('/auth/password-reset/confirm', {
                                method: 'POST',
                                body: {
                                    token: resetToken,
                                    password: newPassword,
                                },
                            }),
                        )
                    }
                >
                    2. Confirm reset
                </button>
            </div>
            <pre className="code">{`python -c "import sqlite3; c=sqlite3.connect('data/shop.db'); print(c.execute('SELECT user_id, token, length(token), used FROM password_resets').fetchall())"`}</pre>
        </div>
    );
}

/* Lab 16: OAuth Flaws */
function Lab16({ onResult }) {
    const [state, setState] = useState('');
    const [code, setCode] = useState('');

    const start = async () => {
        const res = await onResult(
            apiRequest('/oauth/start', { method: 'POST' }),
        );
        if (res?.ok && res.data?.state) setState(res.data.state);
    };

    const authorize = async () => {
        const res = await onResult(
            apiRequest(
                `/oauth/fake/authorize?state=${encodeURIComponent(state)}`,
            ),
        );
        if (res?.ok && res.data?.code) setCode(res.data.code);
    };

    const callback = (s) =>
        onResult(
            apiRequest(
                `/oauth/callback?code=${encodeURIComponent(code)}&state=${encodeURIComponent(s)}`,
                { method: 'POST' },
            ),
        );

    return (
        <div>
            <h2>Lab 16: OAuth Flaws</h2>
            <p className="muted">
                Endpoints: <code>/oauth/start</code> →{' '}
                <code>/oauth/fake/authorize</code> →{' '}
                <code>/oauth/callback</code>
            </p>
            <div className="row">
                <button onClick={start}>1. Start OAuth</button>
                <button disabled={!state} onClick={authorize}>
                    2. Authorize (get code)
                </button>
            </div>
            <div className="row">
                <button
                    className="primary"
                    disabled={!code}
                    onClick={() => callback(state)}
                >
                    3. Callback (matching state)
                </button>
                <button
                    disabled={!code}
                    onClick={() => callback('attacker-controlled')}
                >
                    Exploit: Wrong state
                </button>
                <button disabled={!code} onClick={() => callback('')}>
                    Exploit: Empty state
                </button>
            </div>
            {(state || code) && (
                <p className="muted">
                    state: <code>{state}</code> | code: <code>{code}</code>
                </p>
            )}
        </div>
    );
}

/* Lab 17: Price Tampering */
function Lab17({ token, onResult }) {
    const [qty, setQty] = useState(1);
    const [coupon, setCoupon] = useState('');
    const [clientTotal, setClientTotal] = useState('0.01');

    const addMug = () =>
        onResult(
            apiRequest('/cart/items', {
                method: 'POST',
                token,
                body: { product_id: 1, quantity: Number(qty) },
            }),
        );

    const checkout = (overrideTotal) => {
        const body = {};
        if (coupon.trim()) body.coupon_code = coupon.trim();
        if (overrideTotal !== null) body.total = Number(overrideTotal);
        onResult(apiRequest('/checkout', { method: 'POST', token, body }));
    };

    return (
        <div>
            <h2>Lab 17: Price Tampering</h2>
            <p className="muted">
                Endpoints: <code>POST /cart/items</code>,{' '}
                <code>POST /checkout</code>
            </p>
            <NeedTokenNotice token={token} />
            <div className="row">
                <label>
                    Qty:{' '}
                    <input
                        type="number"
                        style={{ width: 65 }}
                        value={qty}
                        onChange={(e) => setQty(e.target.value)}
                    />
                </label>
                <label>
                    Coupon:{' '}
                    <input
                        style={{ width: 120 }}
                        value={coupon}
                        onChange={(e) => setCoupon(e.target.value)}
                        placeholder="WELCOME10"
                    />
                </label>
                <button onClick={addMug}>1. Add Blue Mug ($12.50)</button>
            </div>
            <div className="row">
                <label>
                    Tampered total:{' '}
                    <input
                        style={{ width: 90 }}
                        value={clientTotal}
                        onChange={(e) => setClientTotal(e.target.value)}
                    />
                </label>
                <button className="primary" onClick={() => checkout(null)}>
                    Normal checkout
                </button>
                <button onClick={() => checkout(clientTotal)}>
                    Exploit: Custom total
                </button>
                <button onClick={() => checkout(0)}>Exploit: $0</button>
                <button onClick={() => checkout(-50)}>Exploit: -$50</button>
            </div>
        </div>
    );
}

/* Lab 18: Race Condition */
function Lab18({ token, onResult }) {
    const [count, setCount] = useState(3);
    const [statuses, setStatuses] = useState([]);

    const addItem = () =>
        onResult(
            apiRequest('/cart/items', {
                method: 'POST',
                token,
                body: { product_id: 1, quantity: 1 },
            }),
        );

    const race = async () => {
        const n = Math.max(2, Math.min(10, Number(count) || 2));
        const results = await Promise.all(
            Array.from({ length: n }, () =>
                apiRequest('/checkout', { method: 'POST', token, body: {} }),
            ),
        );
        setStatuses(results.map((r) => r.status));
        onResult(
            Promise.resolve({
                ...results[0],
                data: {
                    statuses: results.map((r) => r.status),
                    responses: results.map((r) => r.data),
                },
            }),
        );
    };

    return (
        <div>
            <h2>Lab 18: Race Condition</h2>
            <p className="muted">
                Fires concurrent <code>POST /checkout</code> requests against a
                single cart.
            </p>
            <NeedTokenNotice token={token} />
            <div className="row">
                <button onClick={addItem}>1. Add 1 Blue Mug to cart</button>
                <label>
                    Requests:{' '}
                    <input
                        type="number"
                        style={{ width: 65 }}
                        value={count}
                        onChange={(e) => setCount(e.target.value)}
                    />
                </label>
                <button className="primary" onClick={race}>
                    2. Fire concurrent checkouts
                </button>
                <button
                    onClick={() => onResult(apiRequest('/orders', { token }))}
                >
                    Check orders
                </button>
                <button onClick={() => onResult(apiRequest('/products'))}>
                    Check stock
                </button>
            </div>
            {statuses.length > 0 && (
                <p>
                    HTTP statuses: <code>{JSON.stringify(statuses)}</code>
                </p>
            )}
        </div>
    );
}

/* Lab 19: Denial of Service */
function Lab19({ onResult }) {
    const [limit, setLimit] = useState('1000');
    const send = (val) =>
        onResult(apiRequest(`/products/bulk?limit=${encodeURIComponent(val)}`));

    return (
        <div>
            <h2>Lab 19: Denial of Service (Unbounded Limit)</h2>
            <p className="muted">
                Endpoint: <code>GET /products/bulk?limit=...</code>
            </p>
            <div className="row">
                <input
                    style={{ width: 100 }}
                    value={limit}
                    onChange={(e) => setLimit(e.target.value)}
                />
                <button className="primary" onClick={() => send(limit)}>
                    Request
                </button>
                {[1, 100, 101, 0, -1, 1000].map((n) => (
                    <button
                        key={n}
                        onClick={() => {
                            setLimit(String(n));
                            send(n);
                        }}
                    >
                        limit={n}
                    </button>
                ))}
            </div>
        </div>
    );
}

/* Lab 20: Secrets in Git */
function Lab20() {
    return (
        <div>
            <h2>Lab 20: Secrets in Git</h2>
            <p className="muted">
                Repository-level lab (no HTTP endpoint). Run these commands in{' '}
                <code>security-lab/</code>:
            </p>
            <pre className="code">{`git ls-files .env
git show HEAD:.env
pytest tests/security/test_20_secrets_in_git.py`}</pre>
        </div>
    );
}

/* Lab 21: CORS */
function Lab21({ onResult }) {
    const [direct, setDirect] = useState(true);
    return (
        <div>
            <h2>Lab 21: CORS Misconfiguration</h2>
            <p className="muted">
                Toggle direct cross-origin requests (
                <code>http://127.0.0.1:8000</code>) vs Vite proxy (
                <code>/api</code>).
            </p>
            <div className="row">
                <label>
                    <input
                        type="checkbox"
                        checked={direct}
                        onChange={(e) => setDirect(e.target.checked)}
                    />{' '}
                    Use direct cross-origin URL (
                    <code>http://127.0.0.1:8000</code>)
                </label>
            </div>
            <div className="row">
                <button
                    className="primary"
                    onClick={() =>
                        onResult(apiRequest('/products', { direct }))
                    }
                >
                    GET /products
                </button>
                <button
                    onClick={() =>
                        onResult(
                            apiRequest('/products', {
                                method: 'OPTIONS',
                                direct,
                                headers: {
                                    'Access-Control-Request-Method': 'GET',
                                },
                            }),
                        )
                    }
                >
                    OPTIONS /products
                </button>
            </div>
            <p className="muted">
                To test untrusted origins (locked in browsers), run:
            </p>
            <pre className="code">{`curl -i -X OPTIONS http://127.0.0.1:8000/products -H "Origin: http://evil.example" -H "Access-Control-Request-Method: GET"`}</pre>
        </div>
    );
}

/* Lab 22: Vulnerable Dependencies */
function Lab22() {
    return (
        <div>
            <h2>Lab 22: Vulnerable Dependencies</h2>
            <p className="muted">
                Dependency-level lab (no HTTP endpoint). Run these commands in{' '}
                <code>security-lab/</code>:
            </p>
            <pre className="code">{`python -m pip_audit -r requirements.txt
pytest tests/security/test_22_dependencies.py`}</pre>
        </div>
    );
}

/* Lab 23: Failing Open */
function Lab23({ token, onResult }) {
    const [source, setSource] = useState('');
    const send = (s) =>
        onResult(
            apiRequest(`/profile/backup?source=${encodeURIComponent(s)}`, {
                method: 'POST',
                token,
            }),
        );

    return (
        <div>
            <h2>Lab 23: Failing Open on Errors</h2>
            <p className="muted">
                Endpoint: <code>POST /profile/backup?source=...</code>
            </p>
            <NeedTokenNotice token={token} />
            <div className="row">
                <input
                    style={{ width: 260 }}
                    value={source}
                    onChange={(e) => setSource(e.target.value)}
                    placeholder="(empty source)"
                />
                <button className="primary" onClick={() => send(source)}>
                    Run backup
                </button>
            </div>
            <div className="row">
                <button
                    onClick={() => {
                        setSource('');
                        send('');
                    }}
                >
                    Exploit: Empty source
                </button>
                <button
                    onClick={() => {
                        setSource('does-not-exist-dir');
                        send('does-not-exist-dir');
                    }}
                >
                    Exploit: Missing dir
                </button>
                <button
                    onClick={() => {
                        setSource('..');
                        send('..');
                    }}
                >
                    Exploit: ..
                </button>
                <button
                    onClick={() => {
                        setSource('main.py');
                        send('main.py');
                    }}
                >
                    Exploit: File (main.py)
                </button>
                <button
                    onClick={() => {
                        setSource('tests/functional');
                        send('tests/functional');
                    }}
                >
                    Valid: tests/functional
                </button>
            </div>
        </div>
    );
}

/* Lab 24: Logging & Alerting */
function Lab24({ onResult }) {
    const [username, setUsername] = useState('unique-alerting-user');
    const sendFailed = (times) => async () => {
        for (let i = 0; i < times; i++) {
            await onResult(quickLogin(username, 'WrongPassword!'));
        }
    };

    return (
        <div>
            <h2>Lab 24: Logging &amp; Alerting</h2>
            <p className="muted">
                Triggers failed logins and checks whether{' '}
                <code>data/security.log</code> records them.
            </p>
            <div className="row">
                <input
                    value={username}
                    onChange={(e) => setUsername(e.target.value)}
                />
                <button className="primary" onClick={sendFailed(1)}>
                    Send 1 failed login
                </button>
                <button onClick={sendFailed(3)}>Send 3 failed logins</button>
            </div>
            <pre className="code">{`# Bash\ngrep "${username}" data/security.log\n\n# PowerShell\nSelect-String -Path data\\security.log -Pattern "${username}"`}</pre>
        </div>
    );
}

export const LAB_DEFINITIONS = [
    { id: 'lab-01', label: 'Lab 01: SQL Injection', component: Lab01 },
    { id: 'lab-02', label: 'Lab 02: Command Injection', component: Lab02 },
    { id: 'lab-03', label: 'Lab 03: Path Traversal', component: Lab03 },
    { id: 'lab-04', label: 'Lab 04: File Upload', component: Lab04 },
    { id: 'lab-05', label: 'Lab 05: XSS', component: Lab05 },
    { id: 'lab-06', label: 'Lab 06: IDOR', component: Lab06 },
    { id: 'lab-07', label: 'Lab 07: Missing Role Checks', component: Lab07 },
    { id: 'lab-08', label: 'Lab 08: Mass Assignment', component: Lab08 },
    { id: 'lab-09', label: 'Lab 09: SSRF', component: Lab09 },
    { id: 'lab-10', label: 'Lab 10: Weak Password Hash', component: Lab10 },
    { id: 'lab-11', label: 'Lab 11: Brute Force', component: Lab11 },
    { id: 'lab-12', label: 'Lab 12: JWT Flaws', component: Lab12 },
    { id: 'lab-13', label: 'Lab 13: Session Tokens', component: Lab13 },
    { id: 'lab-14', label: 'Lab 14: CSRF', component: Lab14 },
    { id: 'lab-15', label: 'Lab 15: Password Reset', component: Lab15 },
    { id: 'lab-16', label: 'Lab 16: OAuth Flaws', component: Lab16 },
    { id: 'lab-17', label: 'Lab 17: Price Tampering', component: Lab17 },
    { id: 'lab-18', label: 'Lab 18: Race Condition', component: Lab18 },
    { id: 'lab-19', label: 'Lab 19: Denial of Service', component: Lab19 },
    { id: 'lab-20', label: 'Lab 20: Secrets in Git', component: Lab20 },
    { id: 'lab-21', label: 'Lab 21: CORS', component: Lab21 },
    { id: 'lab-22', label: 'Lab 22: Vulnerable Deps', component: Lab22 },
    { id: 'lab-23', label: 'Lab 23: Failing Open', component: Lab23 },
    { id: 'lab-24', label: 'Lab 24: Logging & Alerting', component: Lab24 },
];
