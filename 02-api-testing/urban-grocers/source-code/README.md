# \# Urban Grocers API Testing

# 

# \## Project Overview

# 

# Automated API testing project developed to validate the kit creation functionality of the Urban Grocers application, with a focus on the `name` parameter.

# 

# The project verifies API responses for valid and invalid input values, including boundary conditions and data type validation.

# 

# \## Technologies

# 

# \- Python 3

# \- Requests

# \- Pytest

# \- REST API

# \- JSON

# \- HTTP status codes

# 

# \## Test Coverage

# 

# The test suite includes nine scenarios:

# 

# | Test scenario | Expected result |

# |---|---|

# | Kit name with 1 character | 201 Created |

# | Kit name with 511 characters | 201 Created |

# | Empty kit name | 400 Bad Request |

# | Kit name with 512 characters | 400 Bad Request |

# | Special characters | 201 Created |

# | Leading and trailing spaces | 201 Created |

# | Numbers represented as strings | 201 Created |

# | Missing `name` parameter | 400 Bad Request |

# | Numeric data type | 400 Bad Request |

# 

# \## Project Structure

# 

# \- `configuration.py` — API base URL and endpoint paths.

# \- `data.py` — Request headers and test data.

# \- `sender\_stand\_request.py` — Functions for sending API requests.

# \- `create\_kit\_name\_kit\_test.py` — Automated test cases.

# \- `requirements.txt` — Project dependencies.

# \- `.gitignore` — Files and directories excluded from version control.

# 

# \## Setup and Installation

# 

# 1\. Install Python 3.

# 2\. Install the required dependencies:

# 

# &#x20;  ```bash

# &#x20;  pip install requests pytest

# &#x20;  ```

# 

# 3\. Start an active Urban Grocers API server.

# 4\. Configure the `URBAN\_GROCERS\_URL` environment variable with the active server's base URL.

# 

# \## Running the Tests

# 

# From the project root directory, run:

# 

# ```bash

# pytest create\_kit\_name\_kit\_test.py -v

# ```

# 

# \## Testing Approach

# 

# The project applies:

# 

# \- Positive and negative testing.

# \- Boundary Value Analysis.

# \- Input validation.

# \- HTTP response validation.

# \- Reusable helper functions.

# \- Dynamic authentication token handling.

# 

# \## Author

# 

# \*\*Jair Rafael Lemus Hernandez\*\*

# 

# Junior QA Engineer | API Testing | Python | Pytest

