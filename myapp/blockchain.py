import json
import os
from web3 import Web3
from solcx import compile_source, install_solc

install_solc("0.8.0")

# Connect to Ganache
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:7545"))

w3.eth.default_account = w3.eth.accounts[0]


def load_contract(sol_path, json_path, contract_name):

    with open(sol_path, "r") as file:
        source = file.read()

    compiled_sol = compile_source(source, solc_version="0.8.0")
    contract_interface = compiled_sol[f"<stdin>:{contract_name}"]

    if os.path.exists(json_path):

        with open(json_path, "r") as f:
            data = json.load(f)

        return w3.eth.contract(
            address=data["address"],
            abi=data["abi"]
        )

    Contract = w3.eth.contract(
        abi=contract_interface["abi"],
        bytecode=contract_interface["bin"]
    )

    tx_hash = Contract.constructor().transact()
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

    with open(json_path, "w") as f:
        json.dump({
            "address": tx_receipt.contractAddress,
            "abi": contract_interface["abi"]
        }, f)

    return w3.eth.contract(
        address=tx_receipt.contractAddress,
        abi=contract_interface["abi"]
    )


donation_contract = load_contract(
    r"C:\Users\vidhy\PycharmProjects\organdonation\contract\organdonation.sol",
    r"C:\Users\vidhy\PycharmProjects\organdonation\contract\organdonation_deployed.json",
    "DonationRecord"
)


def add_donation_blockchain(user_id, hospital_id, organ, blood, status, date):

    print("Adding to blockchain:", user_id)

    tx = donation_contract.functions.addDonation(
        int(user_id),
        int(hospital_id),
        organ,
        blood,
        status,
        date
    ).transact()

    receipt = w3.eth.wait_for_transaction_receipt(tx)

    print("Transaction Hash:", receipt.transactionHash)

    return receipt


def get_donations_by_user_id(user_id):

    donation_ids = donation_contract.functions.getDonationsByUser(
        int(user_id)
    ).call()

    records = []

    for d_id in donation_ids:

        data = donation_contract.functions.getDonation(d_id).call()

        records.append({
            "id": data[0],
            "userId": data[1],
            "hospitalId": data[2],
            "organType": data[3],
            "bloodGroup": data[4],
            "status": data[5],
            "date": data[6]
        })

    return records