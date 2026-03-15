// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract DonationRecord {

    struct Donation {
        uint256 id;
        uint256 userId;
        uint256 hospitalId;
        string organType;
        string bloodGroup;
        string status;
        string date;
    }

    Donation[] public donations;

    mapping(uint256 => uint256[]) public userToDonations;

    function addDonation(
        uint256 _userId,
        uint256 _hospitalId,
        string memory _organType,
        string memory _bloodGroup,
        string memory _status,
        string memory _date
    ) public {

        uint256 donationId = donations.length + 1;

        donations.push(
            Donation(
                donationId,
                _userId,
                _hospitalId,
                _organType,
                _bloodGroup,
                _status,
                _date
            )
        );

        userToDonations[_userId].push(donationId);
    }

    function getDonationsByUser(uint256 _userId)
        public
        view
        returns (uint256[] memory)
    {
        return userToDonations[_userId];
    }

    function getDonation(uint256 _id)
        public
        view
        returns (
            uint256,
            uint256,
            uint256,
            string memory,
            string memory,
            string memory,
            string memory
        )
    {
        Donation memory d = donations[_id - 1];

        return (
            d.id,
            d.userId,
            d.hospitalId,
            d.organType,
            d.bloodGroup,
            d.status,
            d.date
        );
    }
}