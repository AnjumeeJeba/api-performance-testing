/*
 * Basic REST API smoke testing using Grafana k6.
 * Runs against an independent local demonstration API.
 */

import http from 'k6/http';
import { check, sleep } from 'k6';

const BASE_URL = 'http://127.0.0.1:8000';

export const options = {
    vus: 1,
    duration: '10s',

    thresholds: {
        http_req_failed: ['rate<0.01'],
        http_req_duration: ['p(95)<500'],
        checks: ['rate==1'],
    },
};

export default function () {
    const healthResponse = http.get(
        `${BASE_URL}/health`
    );

    check(healthResponse, {
        'health endpoint returns 200':
            (r) => r.status === 200,
    });

    const productsResponse = http.get(
        `${BASE_URL}/products`
    );

    check(productsResponse, {
        'products endpoint returns 200':
            (r) => r.status === 200,

        'response contains products':
            (r) => {
                try {
                    const data = r.json();
                    return Array.isArray(data)
                        && data.length > 0;
                } catch {
                    return false;
                }
            },
    });

    sleep(1);
}
