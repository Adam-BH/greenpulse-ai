const axios = require('axios');

axios
	.post('http://127.0.0.1:2326/predict', {
		power_t: 220,
		power_t_1: 210,
		power_t_2: 200,
		hour: 14,
		day: 2,
	})
	.then((res) => {
		console.log(res.data);
	});
