// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/**
 * ThireHitlGate.sol — on-chain HITL gate for ai.ecxi.thire execute paths.
 * Draft-only default: execute directives require PERSONA[0] approval within window.
 * POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC
 */
contract ThireHitlGate {
    address public personaZero;
    uint256 public constant EXPIRY_WINDOW = 11 minutes;

    struct Directive {
        bytes32 payloadHash;
        address agent;
        uint256 createdAt;
        uint256 expiresAt;
        bool approved;
        bool executed;
    }

    mapping(bytes32 => Directive) public directives;

    event Drafted(bytes32 indexed id, bytes32 payloadHash, address agent, uint256 expiresAt);
    event Approved(bytes32 indexed id, address actor);
    event Executed(bytes32 indexed id);

    error NotPersonaZero();
    error UnknownDirective();
    error NotApproved();
    error Expired();
    error AlreadyExecuted();

    constructor(address personaZero_) {
        require(personaZero_ != address(0), "zero persona");
        personaZero = personaZero_;
    }

    function draft(bytes32 id, bytes32 payloadHash, address agent) external returns (bytes32) {
        directives[id] = Directive({
            payloadHash: payloadHash,
            agent: agent,
            createdAt: block.timestamp,
            expiresAt: block.timestamp + EXPIRY_WINDOW,
            approved: false,
            executed: false
        });
        emit Drafted(id, payloadHash, agent, block.timestamp + EXPIRY_WINDOW);
        return id;
    }

    function approve(bytes32 id) external {
        if (msg.sender != personaZero) revert NotPersonaZero();
        Directive storage d = directives[id];
        if (d.createdAt == 0) revert UnknownDirective();
        if (block.timestamp > d.expiresAt) revert Expired();
        d.approved = true;
        d.expiresAt = block.timestamp + EXPIRY_WINDOW;
        emit Approved(id, msg.sender);
    }

    function markExecuted(bytes32 id) external {
        Directive storage d = directives[id];
        if (d.createdAt == 0) revert UnknownDirective();
        if (!d.approved) revert NotApproved();
        if (block.timestamp > d.expiresAt) revert Expired();
        if (d.executed) revert AlreadyExecuted();
        d.executed = true;
        emit Executed(id);
    }

    function isExecutable(bytes32 id) external view returns (bool) {
        Directive storage d = directives[id];
        return d.createdAt != 0 && d.approved && !d.executed && block.timestamp <= d.expiresAt;
    }
}
