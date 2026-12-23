// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/**
 * ThireEngagementAttestation.sol — ai.ecxi.thire chain anchor of record.
 *
 * Estate attestation ABI: attest(string,bytes32,string) — psId + digest24 + meta.
 * Mirrors ActiveDefenseAttestation / RBSOPSAttestation class shape.
 * HOLD / draft rows MUST set hold flag in meta; never silently promote drafts.
 *
 * POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC
 * Class: ai.ecxi.thire.solidity.ThireEngagementAttestation
 */
contract ThireEngagementAttestation {
    struct Entry {
        string psId;
        bytes32 digest24;
        string meta;
        uint256 anchoredAt;
        uint256 height;
    }

    address public owner;
    mapping(bytes32 => Entry) public book;
    bytes32[] public keys;
    uint256 public anchorCount;

    event Anchored(bytes32 indexed digestKey, string psId, bytes32 digest24, string meta, uint256 height, uint256 ts);
    event OwnershipTransferred(address indexed previous, address indexed next);

    error NotOwner();
    error EmptyPsId();
    error ZeroDigest();

    modifier onlyOwner() {
        if (msg.sender != owner) revert NotOwner();
        _;
    }

    constructor() {
        owner = msg.sender;
        emit OwnershipTransferred(address(0), msg.sender);
    }

    function attest(string calldata psId, bytes32 digest24, string calldata meta) external onlyOwner {
        if (bytes(psId).length == 0) revert EmptyPsId();
        if (digest24 == bytes32(0)) revert ZeroDigest();

        bytes32 key = keccak256(abi.encodePacked(psId, digest24));
        bool existed = (book[key].height != 0);
        book[key] = Entry({psId: psId, digest24: digest24, meta: meta, anchoredAt: block.timestamp, height: block.number});
        if (!existed) {
            keys.push(key);
            anchorCount += 1;
        }
        emit Anchored(key, psId, digest24, meta, block.number, block.timestamp);
    }

    function getEntry(bytes32 key) external view returns (Entry memory) {
        return book[key];
    }

    function entryCount() external view returns (uint256) {
        return keys.length;
    }

    function isAnchored(string calldata psId, bytes32 digest24) external view returns (bool) {
        return book[keccak256(abi.encodePacked(psId, digest24))].height != 0;
    }

    function transferOwnership(address next) external onlyOwner {
        emit OwnershipTransferred(owner, next);
        owner = next;
    }
}
