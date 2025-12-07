const axios = require('axios');

axios.get('http://127.0.0.1:2326').then((res) => {
	console.log(res.data);
});
