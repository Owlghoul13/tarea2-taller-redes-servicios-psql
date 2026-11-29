import psycopg2, time, sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 30
try:
    conn = psycopg2.connect(host="172.28.0.10", user="postgres",
                             password="redes2026", connect_timeout=5)
    cur = conn.cursor()
except Exception as e:
    print(f"0.0  # conexion fallo: {e}")
    sys.exit(0)

ok = 0
start = time.time()
for i in range(N):
    try:
        cur.execute("SELECT 1;")
        cur.fetchone()
        ok += 1
    except Exception as e:
        print(f"Fallo en query {i}: {e}")
        break
elapsed = time.time() - start
throughput = ok / elapsed if elapsed > 0 else 0
print(f"{throughput:.2f}  # {ok}/{N} queries en {elapsed:.2f}s")
