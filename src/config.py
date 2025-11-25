MEMBER_INFO_COLUMNS = ['memberId', 'firstName', 'lastName']
MEMBER_PAID_INFO_COLUMNS = ['memberId', 'fullName', 'paidAmount']

MEMBER_INFO_SCHEMA = {'memberId': int, 'firstName': str, 'lastName': str}
MEMBER_PAID_INFO_SCHEMA = {'memberId': int, 'fullName': str, 'paidAmount': int}