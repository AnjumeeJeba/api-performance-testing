/*
 * REST API load testing using Grafana k6.
 * Demonstrates workload configuration and
 * performance threshold validation.
 */

import http from 'k6/http';
import { check, sleep } from 'k6';

const BASE_URL = 'http://127.0.0.1:8000';

export const options = {
    stages: [
        { duration: '15s', target: 5 },
        { duration: '20s', target: 5 },
        { duration: '15s', target: 15 },
        { duration: '20s', target: 15 },
        { duration: '10s', target: 0 },
    ],

    thresholds: {
        http_req_duration: ['p(95)<500'],
        http_req_failed: ['rate<0.01'],
        checks: ['rate>0.99'],
    },

    summaryTrendStats: [
        'avg',
        'min',
        'med',
        'max',
        'p(95)',
        'p(98)',
    ],
};

export default function () {
    const response = http.get(
        `${BASE_URL}/products`
    );

    check(response, {
        'successful response':
            (r) => r.status === 200,

        'valid product list':
            (r) => {
                try {
                    return Array.isArray(r.json());
                } catch {
                    return false;
                }
            },
    });

    sleep(0.5);
}

export function handleSummary(data) {
    return {
        'summary.json': JSON.stringify(
            data, null, 2
        ),
        stdout: 'Load test summary saved.\n',
    };
}
