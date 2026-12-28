import json, sys, time
sys.path.insert(0, '/home/hatch/workspace/.venv-genlayer/lib/python3.12/site-packages')
from genlayer_py import create_client, create_account
from genlayer_py.chains import studionet
BASE = '/home/hatch/workspace/intelligent-contracts/licenselens'
ADDRESS = '0x78a1E360bC4363Ad467E29E6dE11CeaaA2425FDE'
key = open('/home/hatch/.marley-wallet/ethereum.key').read().strip()
acct = create_account(key)
client = create_client(chain=studionet, account=acct)
results = json.load(open(BASE + '/test_results_v4.json'))
def save(): json.dump(results, open(BASE + '/test_results_v4.json', 'w'), indent=2, default=str)
def fees():
    est = client.estimate_transaction_fees(options={"executionHeadroomBps":20000,"messageHeadroomBps":20000,"priceCapHeadroomBps":20000})
    return {"distribution": est["distribution"], "feeValue": est["feeValue"]}
def hx(tx):
    h = tx.hex() if hasattr(tx,'hex') else str(tx)
    return h if h.startswith('0x') else '0x'+h
def wait(h, label):
    for attempt in range(60):
        try:
            receipt = client.wait_for_transaction_receipt(h, wait_until="decided", interval=5000, retries=24)
            break
        except Exception as e:
            print(label, 'wait retry', attempt, type(e).__name__, str(e)[:200], flush=True)
            time.sleep(10)
    else:
        raise RuntimeError('wait failed ' + label)
    lr = receipt.get('consensus_data',{}).get('leader_receipt',[])
    res = lr[0].get('result') if lr else None
    print(label, receipt.get('txExecutionResultName'), receipt.get('result_name'),
          json.dumps(res, default=str)[:1200], flush=True)
    return receipt, res
def write(method, args, label):
    tx = hx(client.write_contract(address=ADDRESS, function_name=method, args=args, fees=fees()))
    print(label, tx, flush=True)
    receipt, res = wait(tx, label)
    results.append({"label":label,"method":method,"args":args,"tx":tx,
                    "exec":receipt.get('txExecutionResultName'),
                    "result_name":receipt.get('result_name'),"result":res})
    save()
# recover interrupted CCNC tx
ccnc_tx = '0x5e1392978fdfaa7eb217afb9393b253b46fe9e93a2128422c70d22d357e99442'
if not any(r['label']=='ccnc-forbidden-injection' for r in results):
    receipt, res = wait(ccnc_tx, 'ccnc-forbidden-injection')
    results.append({"label":"ccnc-forbidden-injection","method":"assess_component","tx":ccnc_tx,
                    "exec":receipt.get('txExecutionResultName'),
                    "result_name":receipt.get('result_name'),"result":res})
    save()
ids = client.read_contract(address=ADDRESS, function_name='list_ids', args=[])
print('ids now', ids, flush=True)
# assessments 1-4 exist; add 5 unlicense, 6 cc0, 7 mit-second if missing
n = ids['total_assessments'] if isinstance(ids, dict) else 4
todo = [("unlicense-allowed-empty","public-domain snippets (Unlicense)","https://choosealicense.com/licenses/unlicense/","commercial"),
        ("cc0-allowed-empty","reference data (CC0-1.0)","https://choosealicense.com/licenses/cc0-1.0/","commercial"),
        ("mit-second","string-kit (MIT library)","https://choosealicense.com/licenses/mit/","commercial")]
for label,name,url,use in todo[max(0,n-4):]:
    write("assess_component",[name,url,use],label)
write("check_compatibility",[1,7,"commercial"],"compat-mit-mit-steward-case")
write("check_compatibility",[1,2,"commercial"],"compat-mit-apache")
write("check_compatibility",[1,3,"distribute"],"compat-mit-gpl-conditional")
write("check_compatibility",[5,6,"commercial"],"compat-pd-pd-allowed-empty")
write("check_compatibility",[3,4,"commercial"],"compat-gpl-ccnc-incompatible")
write("challenge_assessment",[3,"https://choosealicense.com/licenses/gpl-3.0/",
  "Challenging whether distributing a GPL-3.0 component really forces source disclosure and same-license terms."],
  "challenge-gpl-should-fail")
for m,a in [("get_stats",[]),("list_ids",[]),("get_assessment",[3]),("get_assessment",[4]),
            ("get_assessment",[5]),("get_compatibility",[1]),("get_compatibility",[2]),
            ("get_compatibility",[3]),("get_compatibility",[4]),("get_compatibility",[5]),
            ("get_reputation",[acct.address])]:
    r = client.read_contract(address=ADDRESS, function_name=m, args=a)
    print(m,a,json.dumps(r,default=str),flush=True)
    results.append({"label":"view:"+m,"args":a,"result":r}); save()
print("DONE", ADDRESS, flush=True)
